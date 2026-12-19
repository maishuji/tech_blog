"""Render a bilingual catalogue of fictional publication samples."""

from html import escape


# Dates and sources are invented. Titles and detail text stay in their original language.
SAMPLES = (
    {
        "id": "frame-budget", "lang": "en", "date": "2026-03-12",
        "topic": "kos", "format": "article", "title": "A frame budget on paper",
        "source": "Imaginary Console Review",
        "summary": {
            "en": "Sketch a frame budget before measuring rendering costs.",
            "fr": "Esquisser un budget par image avant de mesurer les coûts du rendu.",
        },
        "body": "List input, simulation, and rendering separately. Leave room for unexpected work and compare the sketch with measurements before optimizing.",
    },
    {
        "id": "relance-airflow", "lang": "fr", "date": "2026-02-20",
        "topic": "airflow", "format": "note", "title": "Relancer une tâche sans doublon",
        "source": "Carnet fictif des flux",
        "summary": {
            "en": "Check what happens when an Airflow task processes the same input twice.",
            "fr": "Vérifier le résultat quand une tâche Airflow traite deux fois la même entrée.",
        },
        "body": "Dans cet exemple, chaque exécution réécrit la même partition. Comparer les résultats après deux passages permet de vérifier que la relance ne crée pas de doublon.",
    },
    {
        "id": "controller-check", "lang": "en", "date": "2026-01-08",
        "topic": "kos", "format": "brief", "title": "A controller test checklist adds a reconnection check",
        "source": "Imaginary Console Dispatch",
        "summary": {
            "en": "Add a disconnect and reconnect case to a controller test checklist.",
            "fr": "Ajouter un cas de déconnexion et de reconnexion aux tests de manette.",
        },
        "body": "On 7 January 2026, the fictional Imaginary Console Dispatch announced a new test: disconnect a controller while holding a button, then reconnect it. The checklist asks testers to verify that the old input is cleared.",
    },
)

LABELS = {
    "en": {
        "publications": "Publications", "sample": "Fictional sample",
        "intro": "Illustrative samples only. All sources and dates are fictional.",
        "all": "All publications", "topic": "Topic", "format": "Format",
        "kos": "Dreamcast / KallistiOS", "airflow": "Airflow",
        "article": "Article", "note": "Note", "brief": "Brief",
        "original": "Original language", "en": "English", "fr": "French",
        "date": "Fictional date", "source": "Fictional source",
        "project": "Related project", "filters": "Publication filters",
        "back": "Back to publications",
    },
    "fr": {
        "publications": "Publications", "sample": "Exemple fictif",
        "intro": "Exemples à titre d’illustration. Toutes les sources et dates sont fictives.",
        "all": "Toutes les publications", "topic": "Sujet", "format": "Format",
        "kos": "Dreamcast / KallistiOS", "airflow": "Airflow",
        "article": "Article", "note": "Note", "brief": "Dépêche",
        "original": "Langue originale", "en": "Anglais", "fr": "Français",
        "date": "Date fictive", "source": "Source fictive",
        "project": "Projet associé", "filters": "Filtres de publication",
        "back": "Retour aux publications",
    },
}

FILTERS = {"topic": ("kos", "airflow"), "format": ("article", "note", "brief")}


def _ordered():
    # Stable sorts put the ID in ascending order for equal dates.
    return sorted(sorted(SAMPLES, key=lambda item: item["id"]),
                  key=lambda item: item["date"], reverse=True)


def _detail_path(item):
    return f'publication-{item["id"]}.html'


def _filter_path(kind, value):
    return f"publications-{kind}-{value}.html"


def _link(path, text, lang=None):
    language = f' lang="{lang}"' if lang else ""
    return f'<a class="action" href="{path}"{language}>{escape(text)}</a>'


def _cards(lang, items, heading="h2"):
    labels = LABELS[lang]
    cards = []
    for item in items:
        title = _link(_detail_path(item), item["title"], item["lang"])
        cards.append(
            f'<li class="publication-card"><article>'
            f'<p class="eyebrow">{labels["sample"]} · {labels[item["format"]]}</p>'
            f'<{heading}>{title}</{heading}><p>{escape(item["summary"][lang])}</p>'
            f'<p class="publication-byline"><time datetime="{item["date"]}">{item["date"]}</time>'
            f' · {labels[item["topic"]]} · {labels["original"]}: {labels[item["lang"]]}</p>'
            '</article></li>'
        )
    return '<ul class="publication-list">' + "".join(cards) + '</ul>' if cards else ""


def featured(lang, selection=None):
    """Return a home fragment for up to three sample IDs or exact titles.

    None selects the latest samples; an empty iterable selects none. Unknown
    values are ignored, and matching samples stay in catalogue order.
    """
    labels = LABELS[lang]
    items = _ordered()
    if selection is not None:
        selected = set(selection)
        items = [item for item in items if {item["id"], item["title"]} & selected]
    cards = _cards(lang, items[:3], "h3")
    if not cards:
        return ""
    return (f'<section class="publications-featured" lang="{lang}">'
            f'<h2>{labels["publications"]}</h2>{cards}<p>{_link("publications.html", labels["all"])}</p></section>')


def _filters(labels, current):
    def entry(path, label):
        if path == current:
            return f'<li><span aria-current="page">{escape(label)}</span></li>'
        return f'<li>{_link(path, label)}</li>'

    groups = [f'<ul>{entry("publications.html", labels["all"])}</ul>']
    for kind, values in FILTERS.items():
        links = "".join(entry(_filter_path(kind, value), labels[value]) for value in values)
        groups.append(f'<div><p>{labels[kind]}</p><ul>{links}</ul></div>')
    return (f'<nav class="publication-filters" aria-label="{labels["filters"]}">'
            f'{"".join(groups)}</nav>')


def _listing(lang, title, path, items):
    labels = LABELS[lang]
    return (f'<section class="publications-index" lang="{lang}">'
            f'<h1>{escape(title)}</h1><p class="lead">{labels["intro"]}</p>'
            f'{_filters(labels, path)}{_cards(lang, items)}</section>')


def _detail(lang, item):
    labels = LABELS[lang]
    original = item["lang"]
    date = item["date"]
    topic = item["topic"]
    back_links = [_link("publications.html", labels["all"])]
    for kind in FILTERS:
        value = item[kind]
        back_links.append(_link(_filter_path(kind, value), f'{labels[kind]}: {labels[value]}'))
    navigation = "".join(f'<li>{link}</li>' for link in back_links)
    return (
        f'<article class="publication-detail" lang="{lang}">'
        f'<p class="eyebrow">{labels["sample"]} · {labels[item["format"]]}</p>'
        f'<h1 lang="{original}">{escape(item["title"])}</h1>'
        f'<p class="lead">{escape(item["summary"][lang])}</p>'
        f'<dl class="publication-meta">'
        f'<dt>{labels["original"]}</dt><dd>{labels[original]}</dd>'
        f'<dt>{labels["date"]}</dt><dd><time datetime="{date}">{date}</time></dd>'
        f'<dt>{labels["source"]}</dt><dd lang="{original}">{escape(item["source"])}</dd></dl>'
        f'<p lang="{original}">{escape(item["body"])}</p>'
        f'<p>{labels["project"]}: {_link(f"{topic}.html", labels[topic])}</p>'
        f'<nav class="publication-filters" aria-label="{labels["back"]}">'
        f'<ul>{navigation}</ul></nav></article>'
    )


def pages(lang):
    """Return relative filenames mapped to (title, main HTML fragment, title language)."""
    labels = LABELS[lang]
    items = _ordered()
    title = labels["publications"]
    index = "publications.html"
    result = {index: (title, _listing(lang, title, index, items), lang)}
    for kind, values in FILTERS.items():
        for value in values:
            path = _filter_path(kind, value)
            title = f'{labels["publications"]} — {labels[kind]}: {labels[value]}'
            matches = [item for item in items if item[kind] == value]
            result[path] = (title, _listing(lang, title, path, matches), lang)
    for item in items:
        result[_detail_path(item)] = (item["title"], _detail(lang, item), item["lang"])
    return result
