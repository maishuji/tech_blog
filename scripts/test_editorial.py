import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import editorial


SAMPLE = '''+++
id = "sample-1"
format = "brief"
language = "en"
title = "Example"
summary = "Fictional example"
subject = "Linux"
date = 2026-12-20
event_date = 2026-12-19
sources = ["https://example.org/news"]
audience = "public"
+++
Synthetic **text**.
'''


class EditorialTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.output = root / 'approved'
        self.output.mkdir()
        self.path = root / 'drafts' / 'sample.md'
        self.path.parent.mkdir()
        self.target = self.output / 'sample-1.json'
        self.revision = self.write(SAMPLE)

    def write(self, text):
        self.path.write_text(text, encoding='utf-8')
        return editorial.review(self.path)['revision']

    def test_exact_approval_and_rename(self):
        editorial.export(self.path, self.output, self.revision)
        before = self.target.read_bytes()
        for change in (SAMPLE + 'changed', SAMPLE.replace('Example', 'Renamed')):
            revision = self.write(change)
            with self.assertRaises(ValueError):
                editorial.export(self.path, self.output, self.revision)
            self.assertEqual(self.target.read_bytes(), before)
        editorial.export(self.path, self.output, revision)
        self.assertEqual(list(self.output.iterdir()), [self.target])
        snapshot = json.loads(self.target.read_bytes())
        self.assertEqual(snapshot['title'], 'Renamed')
        self.assertEqual(snapshot['revision'], revision)
        self.assertEqual(snapshot['state'], 'approved')

    def test_invalid_inputs(self):
        for old, new in [('public', 'unlisted'), ('sample-1', '../x'), ('en"', 'de"'),
                         ('brief', 'post'), ('2026-12-19', '2026-02-31'), ('https:', 'file:'),
                         ('Synthetic **text**.', ''), ('Synthetic', '![img](file)'),
                         ('Synthetic', '<img>'), ('summary =', 'secret ='),
                         ('event_date =', '#'), ('sources =', '#'), ('Example', ' ')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                self.write(SAMPLE.replace(old, new))

    def test_private_by_default(self):
        for kind in ('article', 'note'):
            text = SAMPLE.replace('brief', kind)
            for audience in ('', 'audience = "private"'):
                revision = self.write(text.replace('audience = "public"', audience))
                with self.assertRaises(ValueError):
                    editorial.export(self.path, self.output, revision)
        self.assertFalse(self.target.exists())

    def test_external_only(self):
        link = self.path.with_name('link.md')
        link.symlink_to(self.path)
        for path in (link, editorial.ROOT / 'README.md', self.path.parent):
            with self.assertRaises(ValueError):
                editorial.review(path)
        for folder in (self.path.parent, editorial.ROOT):
            with self.assertRaises(ValueError):
                editorial.export(self.path, folder, self.revision)
        self.target.symlink_to(self.path)
        with self.assertRaises(ValueError):
            editorial.export(self.path, self.output, self.revision)

    def test_atomic_failure(self):
        editorial.export(self.path, self.output, self.revision)
        before = self.target.read_bytes()
        revision = self.write(SAMPLE + 'update')
        with patch('editorial.os.replace', side_effect=OSError), self.assertRaises(OSError):
            editorial.export(self.path, self.output, revision)
        self.assertEqual(list(self.output.iterdir()), [self.target])
        self.assertEqual(self.target.read_bytes(), before)

    def test_cli_no_draft_logging(self):
        command = [sys.executable, editorial.__file__]
        result = subprocess.check_output(command + ['review', self.path], text=True)
        self.assertEqual(result.strip(), self.revision)
        args = command + ['export', self.path, '--output', self.output]
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
        subprocess.run(args + ['--approve-public', self.revision], check=True)
        self.assertTrue(self.target.exists())
        self.path.write_text('+++\nprivate-marker\n+++\ntext')
        for missing in (False, True):
            if missing:
                self.path.unlink()
            result = subprocess.run(command + ['review', self.path], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn(b'private-marker', result.stdout + result.stderr)
            self.assertNotIn(str(self.path).encode(), result.stderr)
