# Prévisualisation locale de la vitrine

Depuis la racine du dépôt :

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory preview
```

Ouvrir <http://127.0.0.1:8000/>. La navigation accueil → projet KOS → contact fonctionne sans Django, JavaScript, base de données ni réseau externe. Les liens vers les preuves publiques et le profil GitHub nécessitent Internet. Arrêter le serveur avec `Ctrl+C`.

La fiche locale résume [l’étude de cas KOS](../docs/fiche-provenance-build-kos.md). La page Contact propose le lien e-mail approuvé par le propriétaire ; aucun formulaire ni service SMTP n’est nécessaire. La recette mobile, au clavier et auprès d’un lecteur extérieur relève de T03.
