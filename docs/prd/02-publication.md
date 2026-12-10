# PRD-02 — Publier sans exposer le carnet privé

Statut : proposé. [Plan et tickets](../plan-produit.md) · [frontière de publication](../adr/02-publication.md) · [direction éditoriale](../direction-editoriale.md).

**Publics.** Le lecteur doit pouvoir distinguer une dépêche sourcée d’une opinion personnelle. L’auteur doit pouvoir garder une note pour lui, même lorsque le code du site est public.

**Parcours.** Créer un brouillon privé → choisir format et sujet → prévisualiser → approuver une révision pour une audience précise. Un article explique une démarche ; une note consigne une observation ; une dépêche rapporte un fait attribué. Le processus manuel doit fonctionner avant toute collecte automatisée.

| ID | Exigence et preuve de recette |
| --- | --- |
| E1 | Chaque entrée a un identifiant stable indépendant du titre, un format, un titre, un résumé, une date et un sujet. Renommer le titre ne duplique pas le billet et conserve son URL ou une redirection. |
| E2 | État éditorial et visibilité sont indépendants. Une entrée neuve est privée. Une modification non approuvée ne remplace jamais la révision déjà publique. Tester ces transitions sur des contenus fictifs. |
| E3 | Un lecteur peut parcourir sujets et formats sans JS. L’index affiche des résumés ; le détail distingue sources, commentaire de l’auteur et correction datée. Une dépêche sans source primaire ni date de référence ne peut être publiée. |
| E4 | Sur un jeu public / non listé / privé, prouver que le privé est absent du dépôt public, du contexte de build public, des artefacts, médias et journaux. Le non-listé, s’il est activé, répond par URL directe mais ne figure ni dans les listes ni dans les flux ou le sitemap. |
| E5 | Retirer une révision supprime page et médias dédiés de la prochaine livraison et des index. Examiner les caches ; ne pas promettre l’effacement des copies déjà téléchargées. Un rollback ne doit pas republier un contenu retiré. |

**Hors périmètre :** comptes lecteurs et hébergement de notes confidentielles derrière une URL secrète. Par défaut, le carnet privé reste local ou dans un stockage distinct. Un futur accès privé à distance nécessite une décision sur authentification et autorisations. L’auteur conserve la décision finale, avec ou sans assistance par IA.
