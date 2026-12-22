# Prévisualisation locale de la vitrine

Depuis la racine du dépôt :

```sh
python3 scripts/preview-portfolio.py
```

Ouvrir <http://127.0.0.1:8005/>. La navigation accueil → outillage Dreamcast → contact fonctionne sans Django, JavaScript, base de données ni réseau externe. Les liens vers les preuves publiques sur GitHub nécessitent Internet. Arrêter le serveur avec `Ctrl+C`.

La fiche locale résume [l’étude de cas KOS](../docs/fiche-provenance-build-kos.md). La page Contact propose le lien e-mail approuvé par le propriétaire ; aucun formulaire ni service SMTP n’est nécessaire. La recette mobile, au clavier et auprès d’un lecteur extérieur relève de T03.

Le script utilise le dossier `preview/` de sa propre copie du dépôt. Depuis un autre dossier, passe le chemin du script de cette copie à `python3`. Si le port est occupé, ajoute `--port 8006` et ouvre l’adresse affichée. La branche de travail Django peut être conservée : lance le script depuis un worktree de la vitrine si `preview/` n’existe pas sur ta branche.

## Publications et choix de langue

Utiliser le script ci-dessus : il génère les pages dans un dossier temporaire à chaque démarrage. Redémarrer après modification des fichiers. Les fichiers HTML de `preview/` seuls ne contiennent pas le catalogue ni les menus générés.

- [Menus français](http://127.0.0.1:8005/publications.html) et [menus anglais](http://127.0.0.1:8005/en/publications.html) : les liens conservent la langue de navigation, indépendamment de celle des textes.
- Les articles, notes et dépêches sont des exemples fictifs, sans import ni publication. Les pages de la vitrine restent rédigées en français.
- Vérification locale depuis la racine : `python3 -m unittest discover -s scripts -p 'test_preview.py'`.

## Review one synthetic Markdown draft (local only)

Use Python 3.11+ and two dedicated, trusted sibling directories outside any Git
checkout or served directory. From the repository root, run `mkdir -m 700 ~/demo-drafts ~/demo-approved`.
Do not use shared directories, symlinks or concurrent writers. Save this fictional
UTF-8 example as `~/demo-drafts/example.md`:

```markdown
+++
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
```

Use TOML metadata. Keep the ID unique and unchanged on rename (lowercase ASCII
letters and digits separated by single hyphens, 80 characters maximum).
Use `en` or `fr`. For a `brief`, give the event date and put the primary HTTPS
source first. Both fields are optional for `article` and `note`. Verify the
source yourself: the command does not fetch it. Omit `audience` for private
work. Text only: no media, HTML, literal `<` or `![` in the body.

1. Run `python3 scripts/editorial.py review ~/demo-drafts/example.md`.
   It validates the saved file and prints only its SHA-256 revision.
2. Open that saved file in your editor. Check the ID, facts, dates, links,
   body and intended public audience. Repeat review after **any** edit.
3. Only if you approve, replace `REVISION` below with the reviewed digest:

```sh
python3 scripts/editorial.py export ~/demo-drafts/example.md --output ~/demo-approved --approve-public REVISION
```

Success silently creates or atomically replaces `~/demo-approved/sample-1.json`.
This editorial decision is not authentication. A later private edit does not
withdraw a previous snapshot. On refusal check the paths, fields, audience and
revision; the tool deliberately omits input details from errors. Nothing here
renders Markdown, changes the preview, imports into Django or deploys content.
