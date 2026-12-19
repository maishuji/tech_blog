"""Check the local reading prototype without network access."""

import re
import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import publications

ROOT = Path(__file__).resolve().parents[1]
BUILD = runpy.run_path(str(ROOT / 'scripts/preview-portfolio.py'))['build']


class PreviewTests(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(publications.featured('fr', []), '')
        selected = publications.featured('en', ['frame-budget'])
        self.assertEqual(selected.count('<article>'), 1)
        self.assertIn('publication-frame-budget.html', selected)

    def test_catalogue(self):
        for lang in ('fr', 'en'):
            pages = publications.pages(lang)
            index = pages['publications.html'][1]
            self.assertEqual(index.count('<article>'), 3)
            dates = re.findall(r'datetime="([^"]+)"', index)
            self.assertEqual(len(dates), 3)
            self.assertEqual(dates, sorted(dates, reverse=True))
            for kind, values in publications.FILTERS.items():
                for value in values:
                    listing = pages[f'publications-{kind}-{value}.html'][1]
                    for sample in publications.SAMPLES:
                        self.assertEqual(f'publication-{sample["id"]}.html' in listing,
                                         sample[kind] == value)

    def test_local_links_and_languages(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            BUILD(ROOT / 'preview', root)
            for folder, lang, other in [(root, 'fr', 'en/'), (root / 'en', 'en', '../')]:
                for page in folder.glob('*.html'):
                    html = page.read_text(encoding='utf-8')
                    self.assertIn(f'<html lang="{lang}">', html)
                    self.assertIn(f'href="{other}{page.name}"', html)
                    for link in re.findall(r'(?:href|src)="([^"#]+)', html):
                        if not link.startswith(('https:', 'mailto:')):
                            self.assertTrue((folder / link).is_file(), link)
                for sample in publications.SAMPLES:
                    text = (folder / f'publication-{sample["id"]}.html').read_text(encoding='utf-8')
                    self.assertIn(f'<title lang="{sample["lang"]}">{sample["title"]}</title>', text)
                    self.assertIn(f'<p lang="{sample["lang"]}">{sample["body"]}</p>', text)
