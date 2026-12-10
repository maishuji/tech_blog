# ADR-02 — Publier une révision approuvée, pas le stock de veille

**Statut : proposé.** Portée : [publication](../prd/02-publication.md) et [collecte](../prd/03-depeches.md). Décideur : propriétaire.

**Contexte.** L’import Django actuel met à jour par titre et le modèle ne sépare pas brouillon et publication. Une étiquette « privé » dans un dépôt public n’empêche pas la lecture du fichier brut ou de son historique.

**Choix proposé.** Garder le stock de travail hors du dépôt public. L’auteur approuve un identifiant, une révision et une audience ; seul un export explicite de cette révision et de ses médias alimente le site. Le collecteur écrit dans le stock de travail, jamais dans l’export. Un élément non listé reste public par URL ; il ne convient qu’à un contenu que l’auteur accepte de partager. Une note privée n’est jamais exportée.

**Alternatives écartées.** Masquer des liens, utiliser `robots.txt` ou filtrer seulement les pages de liste ne protège pas les sources ou les médias. Une application authentifiée permettrait la consultation privée en ligne mais demanderait contrôle de chaque accès et tests dédiés ; ce besoin n’est pas établi pour le lancement.

**Conséquences et repli.** Le contenu public est un instantané ; une correction demande une nouvelle approbation. Prévoir un registre des retraits vérifié aussi lors des restaurations. Si la sélection ou la vérification d’audience échoue, bloquer la livraison plutôt que publier par défaut ; en cas de retrait sensible, servir une page minimale saine plutôt qu’une ancienne copie.

**Réexamen.** Si plusieurs éditeurs ou un accès privé distant deviennent nécessaires, proposer un nouvel ADR. Acceptation : consigner date et issue après revue d’un exemple fictif pour chacune des trois audiences.
