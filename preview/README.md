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
