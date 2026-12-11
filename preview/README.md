# Prévisualisation locale de la vitrine

Depuis la racine du dépôt :

```sh
python3 scripts/preview-portfolio.py
```

Ouvrir <http://127.0.0.1:8005/>. La navigation accueil → outillage Dreamcast → contact fonctionne sans Django, JavaScript, base de données ni réseau externe. Les liens vers les preuves publiques sur GitHub nécessitent Internet. Arrêter le serveur avec `Ctrl+C`.

La fiche locale résume [l’étude de cas KOS](../docs/fiche-provenance-build-kos.md). La page Contact propose le lien e-mail approuvé par le propriétaire ; aucun formulaire ni service SMTP n’est nécessaire. La recette mobile, au clavier et auprès d’un lecteur extérieur relève de T03.

Le script utilise le dossier `preview/` de sa propre copie du dépôt. Depuis un autre dossier, passe le chemin du script de cette copie à `python3`. Si le port est occupé, ajoute `--port 8006` et ouvre l’adresse affichée. La branche de travail Django peut être conservée : lance le script depuis un worktree de la vitrine si `preview/` n’existe pas sur ta branche.
