"""Validate one external draft or explicitly approve a local snapshot."""

import argparse
import hashlib
import json
import os
import re
import tempfile
import tomllib
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'id', 'format', 'language', 'title', 'summary', 'subject', 'date'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def external(path):
    resolved = path.resolve(strict=True)
    require(resolved == path.absolute() and not resolved.is_relative_to(ROOT),
            'Use an external path without links or parent traversal.')
    for directory in (resolved, *resolved.parents):
        require(not os.path.lexists(directory / '.git'), 'Keep content outside Git.')
    return resolved


def validate_source(url):
    require(isinstance(url, str) and not re.search(r'[\s\\\x00-\x1f\x7f]', url),
            'Invalid source.')
    parts = urlsplit(url)
    require(parts.scheme == 'https' and parts.hostname and parts.username is None
            and parts.port != 0, 'Use an HTTPS source without credentials.')


def review(path):
    draft = external(path)
    require(draft.suffix == '.md' and draft.is_file() and draft.stat().st_nlink == 1,
            'Expected one regular Markdown file.')
    raw = draft.read_bytes()
    text = raw.decode('utf-8').replace('\r\n', '\n')
    header, separator, body = text.partition('\n+++\n')
    require(header.startswith('+++\n') and separator and body.strip(), 'Missing metadata or text.')
    require('\x00' not in text and '![' not in body and '<' not in body,
            'Only text Markdown without images or HTML is supported.')
    data = tomllib.loads(header[4:])
    require(FIELDS <= data.keys() <= FIELDS | {'audience', 'sources', 'event_date'},
            'Check metadata fields.')
    for key in FIELDS - {'date'}:
        require(isinstance(data[key], str) and data[key].strip(), f'Invalid {key}.')
    require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', data['id']) and len(data['id']) <= 80,
            'Invalid stable ID.')
    require(data['format'] in ('article', 'note', 'brief') and data['language'] in ('fr', 'en'),
            'Invalid format or language.')
    require(data.setdefault('audience', 'private') in ('private', 'public'), 'Unknown audience.')
    sources = data.setdefault('sources', [])
    require(isinstance(sources, list), 'Expected a source list.')
    for url in sources:
        validate_source(url)
    if data['format'] == 'brief':
        require(sources and 'event_date' in data, 'Brief requires a primary source and event date.')
    for key in ('date', 'event_date'):
        if key in data:
            require(type(data[key]) is date, 'Expected a calendar date.')
            data[key] = data[key].isoformat()
    return dict(data, markdown=body, revision=hashlib.sha256(raw).hexdigest())


def export(path, output, approval):
    data = review(path)
    require(data['audience'] == 'public' and approval == data['revision'],
            'Public audience and exact approval required.')
    folder = external(output)
    require(folder.is_dir() and not folder.is_relative_to(path.absolute().parent)
            and not path.absolute().is_relative_to(folder), 'Use separate sibling directories.')
    target = folder / (data['id'] + '.json')
    require(not target.is_symlink(), 'Refusing linked destination.')
    if target.exists():
        require(target.is_file(), 'Invalid destination.')
        previous = json.loads(target.read_text(encoding='utf-8'))
        require(isinstance(previous, dict) and previous.get('id') == data['id']
                and previous.get('state') == 'approved', 'Unexpected existing file.')
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as pending:
        try:
            pending.write(json.dumps(dict(data, state='approved')).encode('utf-8'))
            pending.close()
            os.replace(pending.name, target)
        finally:
            Path(pending.name).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(required=True, dest='action')
    commands.add_parser('review').add_argument('draft', type=Path)
    approve = commands.add_parser('export', allow_abbrev=False)
    approve.add_argument('draft', type=Path)
    approve.add_argument('--output', type=Path, required=True)
    approve.add_argument('--approve-public', required=True)
    args = parser.parse_args()
    try:
        if args.action == 'review':
            print(review(args.draft)['revision'])
        else:
            export(args.draft, args.output, args.approve_public)
    except (OSError, ValueError, RuntimeError, OverflowError):
        parser.exit(1, 'Refused: check paths, metadata, audience and revision.\n')


if __name__ == '__main__':
    main()
