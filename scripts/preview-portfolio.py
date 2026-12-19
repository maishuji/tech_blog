#!/usr/bin/env python3
"""Serve the static portfolio on localhost without Django."""

import argparse
from functools import partial
from html import escape, unescape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from posixpath import relpath
from shutil import copyfile
from tempfile import TemporaryDirectory
from urllib.parse import quote


SOURCE_PAGES = ("index.html", "kos.html", "airflow.html", "contact.html")
ASSETS = ("style.css", "stack.svg")
REQUIRED_FILES = (*SOURCE_PAGES, *ASSETS)
LANGUAGES = {"fr": "Français", "en": "English"}
LABELS = {
    "fr": ("Accueil", "Projets", "Publications", "Contact", "Navigation principale", "Langue", "Ingénierie logicielle"),
    "en": ("Home", "Projects", "Publications", "Contact", "Main navigation", "Language", "Software engineering"),
}
ENGLISH_TITLES = {
    "index.html": "Quentin Cartier — Software engineering",
    "kos.html": "Dreamcast build tooling — Quentin Cartier",
    "airflow.html": "Data consolidation with Airflow — Quentin Cartier",
    "contact.html": "Contact — Quentin Cartier",
}


def _url(filename, lang, target, target_lang):
    current_dir = PurePosixPath("en" if lang == "en" else ".", filename).parent
    target_path = PurePosixPath("en" if target_lang == "en" else ".", target)
    return quote(relpath(target_path, current_dir))


def _navigation(filename, lang, projects=False):
    home, project, publications, contact, main_label, language_label, _ = LABELS[lang]
    home_url = _url(filename, lang, "index.html", lang)
    project_url = "#projets" if filename == "index.html" else home_url + "#projets"
    projects_active = projects or filename in ("kos.html", "airflow.html")
    menu = (
        (home, home_url, "page" if filename == "index.html" and not projects else None),
        (project, project_url, "location" if projects_active else None),
        (publications, _url(filename, lang, "publications.html", lang),
         "page" if filename == "publications.html" else "location" if filename not in SOURCE_PAGES else None),
        (contact, _url(filename, lang, "contact.html", lang), "page" if filename == "contact.html" else None),
    )
    links = []
    for label, href, state in menu:
        current = f' aria-current="{state}"' if state else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')

    switches = []
    for code, name in LANGUAGES.items():
        href = _url(filename, lang, filename, code)
        if projects:
            href += "#projets"
        current = ' aria-current="true"' if code == lang else ""
        switches.append(f'<a href="{href}" lang="{code}" hreflang="{code}"{current}>{name}</a>')
    variant = " nav-projects" if projects else " nav-default"
    return (
        f'<nav class="site-nav{variant}" aria-label="{main_label}">{" ".join(links)}</nav>\n'
        f'    <nav class="languages{variant}" aria-label="{language_label}">{" ".join(switches)}</nav>'
    )


def _page(filename, lang, title, body_class, main, featured="", source_lang=None, title_lang=None):
    navigation = _navigation(filename, lang)
    target_style = ""
    if filename == "index.html":
        navigation += "\n    " + _navigation(filename, lang, projects=True)
        target_style = """
  <style>
    .topbar .nav-projects, body:has(#projets:target) .topbar .nav-default { display: none; }
    body:has(#projets:target) .topbar .nav-projects { display: flex; }
  </style>"""
    # Keep the original home sections as direct children of main in French.
    # In English only the reused content is French; featured is localized.
    main_lang = f' lang="{source_lang}"' if source_lang else ""
    if filename == "index.html" and lang != source_lang:
        main = f'\n    <div{main_lang}>{main}    </div>\n'
        main_lang = ""
    stylesheet = _url(filename, lang, "style.css", lang)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title lang="{title_lang or lang}">{escape(title)}</title>
  <link rel="stylesheet" href="{stylesheet}">{target_style}
</head>
<body class="{body_class}">
  <header class="topbar">
    <span class="brand"><b aria-hidden="true">QC</b> <span>Quentin Cartier</span></span>
    {navigation}
  </header>
  <main{main_lang}>{main}{featured}</main>
  <footer><span>Quentin Cartier</span><span>{LABELS[lang][-1]}</span></footer>
</body>
</html>
"""


def build(preview: Path, destination: Path) -> None:
    """Generate both language trees from the HTML inputs and publication provider."""
    from publications import featured, pages

    sources = {}
    for filename in SOURCE_PAGES:
        source = (preview / filename).read_text(encoding="utf-8")
        title = unescape(source.split("<title>", 1)[1].split("</title>", 1)[0])
        main = source.split("<main>", 1)[1].split("</main>", 1)[0]
        sources[filename] = (title, main)

    for lang in LANGUAGES:
        folder = destination / ("en" if lang == "en" else ".")
        folder.mkdir(parents=True, exist_ok=True)
        for asset in ASSETS:
            copyfile(preview / asset, folder / asset)
        for filename, (title, main) in sources.items():
            if lang == "en":
                title = ENGLISH_TITLES[filename]
            extra = featured(lang, selection=("frame-budget", "relance-airflow", "controller-check")) if filename == "index.html" else ""
            html = _page(filename, lang, title, Path(filename).stem, main, extra, source_lang="fr")
            (folder / filename).write_text(html, encoding="utf-8")
        for filename, (title, main, title_lang) in pages(lang).items():
            path = PurePosixPath(filename)
            if (path.is_absolute() or ".." in path.parts or path.suffix != ".html"
                    or path.as_posix() != filename or filename in SOURCE_PAGES or path.parts[0] == "en"):
                raise ValueError(f"Invalid publication filename: {filename!r}")
            output = folder / path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(_page(filename, lang, title, "publications", main, title_lang=title_lang), encoding="utf-8")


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

    with TemporaryDirectory(prefix="portfolio-preview-") as temporary:
        destination = Path(temporary)
        try:
            build(preview, destination)
        except (ImportError, OSError, ValueError) as exc:
            parser.exit(1, f"Could not build the portfolio preview: {exc}\n")

        handler = partial(SimpleHTTPRequestHandler, directory=str(destination))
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
