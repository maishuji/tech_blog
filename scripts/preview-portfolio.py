#!/usr/bin/env python3
"""Serve the static portfolio on localhost without Django."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


REQUIRED_FILES = ("index.html", "kos.html", "airflow.html", "contact.html", "style.css", "stack.svg")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8005, help="local port (default: 8005)")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")

    preview = Path(__file__).resolve().parents[1] / "preview"
    missing = [name for name in REQUIRED_FILES if not (preview / name).is_file()]
    if missing:
        parser.exit(1, f"Incomplete portfolio preview in {preview}: {', '.join(missing)}\n")

    handler = partial(SimpleHTTPRequestHandler, directory=str(preview))
    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    except OSError as exc:
        parser.exit(1, f"Could not start the preview on port {args.port}: {exc}\nTry --port with a free port.\n")

    with server:
        print(f"Portfolio preview: http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
