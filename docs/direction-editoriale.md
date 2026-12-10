# Direction éditoriale

## Objet et statut

Ce document propose une orientation éditoriale et une évolution progressive de l’expérience du blog. Il s’agit d’une recommandation, pas d’une description de fonctions déjà disponibles. Le site existant est une application Django proposant une page d’accueil, une liste paginée d’articles filtrable par tag, une page de détail, ainsi que des pages de présentation et de contact. Le modèle `BlogPost` contient un titre, un contenu, une date de création et des tags; il ne représente pas encore des formats éditoriaux distincts.

La ligne directrice proposée : publier des retours techniques concrets, expliquer les décisions et limites, et offrir deux entrées complémentaires — une lecture rapide des sujets récents et une présentation claire du parcours professionnel.

## Publics et parcours

### Recruteur ou personne qui découvre le site

En quelques secondes, cette personne doit comprendre qui écrit, dans quels domaines, et où trouver une preuve de compétence. Le parcours recommandé est :

1. Une introduction courte qui présente la personne et ses domaines techniques, sans promesse marketing.
2. Un lien visible vers « Parcours » ou « À propos », le CV public s’il existe, et les moyens de contact choisis.
3. Une sélection limitée de projets ou d’articles représentatifs, avec rôle, problème, démarche, résultat vérifiable et limites.
4. Un accès à la liste complète pour approfondir.

Ne pas présumer que des chiffres, résultats d’entreprise, noms de clients ou détails de systèmes peuvent être rendus publics. Chaque cas doit être relu pour vérifier les droits de publication et retirer les données sensibles.

### Lecteur en veille technique

Cette personne cherche des sujets pertinents et une lecture efficace, puis souhaite pouvoir approfondir et retrouver les sources. Le parcours recommandé est :

1. Filtrer ou parcourir les publications par sujet et format.
2. Voir immédiatement la date, le type de contenu, un résumé et le temps de lecture estimé si celui-ci est fiable.
3. Lire un article approfondi ou une note concise; pour une dépêche, accéder aux sources primaires et à l’analyse explicitement séparée.
4. Retrouver les publications connexes par tags et liens internes.

Les deux parcours peuvent partager une page d’accueil. Ils ne nécessitent ni interface animée ni navigation dépendant de JavaScript : des liens HTML, des formulaires GET et un contenu hiérarchisé suffisent.

## Formats éditoriaux

Les trois formats ci-dessous sont une proposition. Ils ne sont pas des types de contenu pris en charge par le modèle actuel.

| Format | But | Contenu attendu |
| --- | --- | --- |
| **Article** | Expliquer en profondeur une réalisation, un concept ou un retour d’expérience. | Contexte, question ou problème, démarche, éléments techniques reproductibles quand c’est possible, résultat, limites, sources et date de publication. Les affirmations sur un résultat doivent être étayées ou qualifiées. |
| **Note** | Conserver une observation ou un apprentissage ciblé sans prétendre à un tutoriel complet. | Idée principale dès le début, contexte minimal, exemple ou référence utile, date et éventuelles réserves. Indiquer clairement ce qui reste à vérifier. |
| **Dépêche** | Signaler une nouvelle technique ou une publication externe avec une mise en contexte courte. | Date de l’événement et de la note, lien direct vers la source primaire, résumé attribué à sa source, commentaire propre séparé, pertinence et incertitudes. Éviter de recopier l’article source. |

Un format n’est pas un niveau de qualité différent. Une note peut être utile et exacte; une dépêche n’est pas une validation indépendante. Signaler les corrections importantes et conserver une trace de mise à jour dans la publication concernée.

## Parcours mobile sans JavaScript — wireframe textuel

Ordre de lecture vertical, utilisable au clavier et compréhensible sans scripts. Les actions sont des liens ou formulaires HTML standards; la mise en page s’adapte en CSS.

```text
┌──────────────────────────────┐
│ Nom / identité               │
│ Projets   Veille   Parcours  │  navigation par liens
├──────────────────────────────┤
│ Présentation en 2–3 phrases  │
│ Domaines techniques          │
│ [Voir le parcours] [Contact] │
├──────────────────────────────┤
│ Projet sélectionné           │
│ Problème résolu en une ligne │
│ [Démonstration] [Étude de cas]│
│ Résultat vérifié et limite   │
├──────────────────────────────┤
│ Publications récentes        │
│ [Format / sujet] (lien)      │
│ Titre lié                    │
│ Date · résumé                │
│ ...                          │
├──────────────────────────────┤
│ Parcourir les sujets         │
│ Formulaire GET [Sujet ▾]     │
│ [Filtrer]                    │
│ Pages précédentes / suivantes│
├──────────────────────────────┤
│ À propos · contact · flux*   │
└──────────────────────────────┘

* Un flux ne sera proposé que s’il existe et reste maintenu.
```

Sur une page d’article : titre, format, date de publication et de mise à jour si nécessaire, résumé, corps lisible, sources, tags, puis liens vers des contenus connexes et retour à la liste. Une table des matières peut être générée côté serveur à partir des titres; elle ne doit pas être indispensable à la compréhension. Le contenu principal doit rester accessible si CSS échoue. Éviter les intitulés reposant uniquement sur une icône, les contrôles à déclenchement automatique et les animations nécessaires à la navigation.

## Veille minimale, traçable et contrôlée

Le pipeline suivant est un processus éditorial manuel léger, pas une fonctionnalité actuellement implémentée dans l’application.

1. **Repérer** : examiner périodiquement une petite liste de sources choisies — documentation officielle, billets d’ingénierie identifiés, publications de recherche ou avis éditeur pertinents. Consigner le lien canonique, le titre, l’auteur ou l’organisme et la date observée. Ne pas aspirer de contenu en masse.
2. **Qualifier** : noter la date de publication et, si elle diffère, la date de l’événement; identifier la source primaire; distinguer faits vérifiables, déclarations de l’éditeur, interprétation personnelle et inconnues. Vérifier les liens et le contexte avant d’écrire.
3. **Sélectionner** : publier seulement si le sujet intéresse les lecteurs visés et apporte une explication, une expérience ou une mise en contexte. Une simple reprise de titre n’est pas suffisante.
4. **Rédiger** : choisir article, note ou dépêche; relier chaque affirmation importante à une source ou la présenter explicitement comme une observation ou une hypothèse. Citer et paraphraser plutôt que reproduire; respecter licences et droits d’auteur.
5. **Relire** : contrôler exactitude, attribution, dates, liens, clarté, accessibilité, orthographe, sécurité et confidentialité. Vérifier aussi qu’aucun secret, identifiant, donnée personnelle ou détail non autorisé n’apparaît dans les exemples ou captures.
6. **Publier et corriger** : consigner date, statut éditorial et références dans le contenu ou un registre accessible à l’auteur; relire le rendu mobile et les liens. Si une erreur substantielle est découverte, corriger la publication et expliquer la correction lorsque cela aide le lecteur.

Trace minimale par entrée de veille : URL canonique; organisme/auteur; date de publication et date de consultation; nature de la source (primaire ou secondaire); question ou affirmation à vérifier; décision (écarter, garder, approfondir); destination éditoriale éventuelle. Cette trace sert à retrouver l’origine d’une dépêche, non à présenter une source comme preuve de toutes ses affirmations.

### Quand automatiser les dépêches ?

Commencer avec un seul flux RSS autorisé. À chaque passage, conserver identifiant de source, URL canonique et date de collecte ; mettre à jour le candidat existant plutôt que créer une seconde dépêche. Si une source est indisponible, garder la dernière publication intacte. Un résumé assisté par IA reste une **proposition**, sans droit de publication. Afficher la source à côté du résumé pour permettre de corriger un contresens ou de rejeter l’entrée. Séparer état de travail (`collecté`, `à relire`, `approuvé`, `écarté`) et visibilité (`privé`, `non listé`, `public`). Un brouillon commence privé. Seule une version explicitement approuvée pour diffusion sort du stock privé ; une modification ultérieure repart en relecture.

Premier test de valeur : sur deux passages du même flux, aucun doublon ; après une panne, reprise sans republier ; une correction reste rattachée à sa source ; aucun candidat refusé dans le site, ses flux ou ses artefacts. Mesurer les minutes de relecture par dépêche retenue plutôt que le volume de texte généré. Un job planifié suffit pour cette expérience ; Airflow devient intéressant si le besoin de rejouer des étapes indépendantes apparaît. Le Pi peut collecter quand il est allumé, sans conditionner la disponibilité de la vitrine.

## Public, privé et non listé

- **Public** : contenu destiné à être indexé et partagé. Avant publication, valider les droits, la précision, les liens, l’accessibilité et l’absence de données confidentielles. Une page publique peut être copiée, archivée ou indexée.
- **Privé** : brouillons, notes de recherche, informations de contact non destinées au public et éléments de relecture restent hors du dépôt public et de ses documents. Ne jamais utiliser un dépôt public comme espace de brouillon confidentiel.
- **Non listé** : URL difficile à deviner ou absente de la navigation ne signifie pas privé. Un lien peut être transmis, découvert dans des journaux ou partagé par erreur; le contenu doit être considéré comme accessible à toute personne qui obtient l’URL. Ne pas y placer secrets, données personnelles ou contenus soumis à restriction. Pour un accès réellement réservé, utiliser une authentification et des contrôles adaptés plutôt que compter sur l’obscurité de l’URL.

Ce document est destiné au dépôt public : il ne contient volontairement ni coordonnées privées, ni informations d’accès, ni détails d’infrastructure confidentiels.

## Références observées

Consultation des pages d’accueil via `fetch` le **10 décembre 2026**. L’extraction fournit le contenu textuel et l’ordre des éléments rendus accessibles par la page, mais pas une capture de navigateur, une inspection responsive, ni une mesure d’accessibilité. Les observations visuelles ci-dessous sont donc limitées à l’organisation perceptible dans cette extraction; elles ne prétendent pas décrire précisément couleurs, typographie ou mise en page à l’écran.

### Spotify Engineering — <https://engineering.atspotify.com/>

- **Structure observée :** introduction au blog, liste datée de billets avec titres, résumés et catégories, bouton de chargement supplémentaire, puis inscription à une lettre d’information. Plusieurs contenus montrent un résumé introductif.
- **Rendu visuel :** le texte seul ne permet pas de confirmer la grille, la largeur des colonnes, l’apparence des cartes ni le comportement mobile. Les catégories et résumés sont des éléments structurels, pas une description de leur style.
- **Leçon retenue :** exposer vite les thèmes et le sujet des articles; proposer des résumés suffisamment informatifs. Pour ce site, les liens et une pagination HTML restent préférables à une action dont le fonctionnement dépendrait d’un script.

### Cloudflare Blog — <https://blog.cloudflare.com/>

- **Structure observée :** flux d’articles avec titre, date, auteurs et résumé, catégories thématiques, navigation vers des catégories et langues, ainsi qu’une zone d’inscription.
- **Rendu visuel :** la sortie textuelle ne révèle ni la hiérarchie visuelle exacte ni le rendu des modules, et ne suffit pas à valider leur ergonomie sur mobile.
- **Leçon retenue :** attribuer clairement les contenus et faciliter le parcours par thème. Un petit blog personnel peut reprendre cette clarté sans reproduire une navigation de grande plateforme ni ajouter une inscription sans besoin démontré.

### Increment — <https://increment.com/>

- **Structure observée :** édition organisée par numéro et thème, contributions titrées avec auteur et résumé, navigation par sujets et accès aux anciens numéros. La page consultée présente un numéro consacré à la planification et une archive d’éditions.
- **Rendu visuel :** l’extraction montre l’ordre et les niveaux de titres mais pas la composition graphique de la page, le support effectif des écrans étroits ou l’effet des images.
- **Leçon retenue :** un fil éditorial explicite et des archives structurées donnent du contexte au-delà de la simple date. Une rubrique thématique ou une sélection de dossiers pourrait être ajoutée plus tard, sans imposer un format périodique artificiel.

## Comparaison avec le site existant et évolution proposée

L’application possède déjà des briques utiles : accueil avec les cinq billets récents, liste paginée de cinq billets, filtrage par tag, détail avec date et tags, et rédaction Markdown. Le modèle n’a pas de résumé, de date de mise à jour, d’auteur visible ni de champ de format; le format actuel est donc essentiellement celui d’un article. Sur la page de liste, le contenu complet converti depuis Markdown est affiché, ce qui rend les aperçus potentiellement longs; les titres et résumés ne forment pas encore une carte éditoriale dédiée. L’accueil emploie une présentation générique (« My Blog ») qui ne répond pas, à elle seule, au parcours de découverte professionnelle.

Priorités proposées, sans présumer d’une implémentation autorisée ou déjà planifiée :

1. **Éditorial avant technique :** définir une courte présentation, les thèmes suivis et quelques publications représentatives; employer un titre et un résumé distinctifs.
2. **Améliorer la découverte :** afficher sur la liste un extrait plutôt que tout le corps, avec date, titre lié, tags et résumé; conserver pagination et filtre utilisables avec requêtes GET sans JavaScript.
3. **Rendre les formats lisibles :** décider si les formats note et dépêche ont un besoin récurrent avant de modifier le modèle. Commencer éventuellement par une convention éditoriale explicite, puis ne formaliser en champs distincts que si le volume le justifie.
4. **Renforcer la traçabilité :** pour les dépêches, inclure date, source primaire, attribution, liens et séparation entre information rapportée et analyse.
5. **Soigner le mobile et l’accessibilité :** vérifier la lecture sans script, la hiérarchie des titres, le contraste, le clavier, les libellés de liens et le débordement des blocs de code.

Ces points sont des orientations. Ils ne constituent pas une affirmation selon laquelle les changements existent dans le code ou ont été validés par un test visuel.
