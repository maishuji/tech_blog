# De blog technique à vitrine : plan de livraison

**Proposition pour revue, pas autorisation de déployer.** Objectif du premier jalon : valider en local un parcours où un lecteur comprend le profil, vérifie une réalisation et trouve le contact. L’hébergeur et le domaine sont choisis ([ADR-01](adr/01-diffusion.md), [#48](https://github.com/maishuji/tech_blog/issues/48)) ; la mise en ligne reste à faire et ne bloque aucun jalon actuel. La collecte automatisée ne fait pas partie du chemin critique. Ce plan définit l’ordre et la recette ; après création, les issues GitHub portent l’avancement réel.

## Documents de référence

| Besoin | Contrat produit | Décision proposée |
| --- | --- | --- |
| Présenter un travail vérifiable | [PRD-01 · Vitrine](prd/01-vitrine.md) | [ADR-01 · Diffusion](adr/01-diffusion.md) |
| Publier des formats variés sans divulguer le carnet | [PRD-02 · Publication](prd/02-publication.md) | [ADR-02 · Frontière public/privé](adr/02-publication.md) |
| Réduire le travail de collecte | [PRD-03 · Dépêches](prd/03-depeches.md) | ADR-02 ; aucune dépendance à un orchestrateur imposée |

## Jalons et portes de sortie

1. **M0 — Cadrage.** Le propriétaire confirme une première preuve partageable et un contact public. Le mode de diffusion n’est pas à décider pour commencer. Sortie : PRD prioritaires revus, ADR relus avec décision ou report motivé (ADR-01 peut rester proposé sans bloquer M1), ticket réel associé à la PR de cadrage.
2. **M1 — Vitrine validée en local.** Préparer le contenu et le prototype en parallèle. Sortie : V1–V5 démontrés localement, avec des contenus autorisés à la diffusion. Aucun hébergement ni déploiement requis.
3. **M2 — Publication maîtrisée.** Ajouter les parcours éditoriaux à la vitrine validée. Sortie : E1–E5 démontrés, y compris retrait et contrôle de l’artefact final. Si l’accès authentifié est demandé, ouvrir un ADR distinct ; ne pas substituer une URL non listée.
4. **M3 — Pilote de dépêches.** Commencer seulement quand l’approbation manuelle fonctionne. Sortie : D1–D4 démontrés et décision écrite de conserver, modifier ou arrêter le pilote ; décider de l’arrêter est un résultat valide.

## Backlog prêt à convertir en issues

Les identifiants `Txx` sont **locaux**. Rechercher un doublon avant création ; consigner ensuite le lien GitHub réel à côté du ticket. Chaque ligne donne le titre, la dépendance et la preuve qui permettront de rédiger l’issue. Ne créer en détail que le prochain jalon accepté.

| Ticket / jalon | Titre de l’issue à ouvrir | Après | Périmètre et preuve de clôture |
| --- | --- | --- | --- |
| [T00 · M0 — #16](https://github.com/maishuji/tech_blog/issues/16) | Valider le plan, les PRD et le circuit issue → PR | — | Revue des documents, décisions initiales consignées, modèles utilisables ; pas de code produit. |
| [T01 · M1 — #20](https://github.com/maishuji/tech_blog/issues/20) | Publier une première étude de cas vérifiable en prévisualisation | T00 | V2 : contenu autorisé, preuve accessible sans compte, limite explicitée. Première proposition plateforme : expliquer la provenance d’une image KOS avec un manifeste et un exemple compilé ; variante data : décrire un échec puis une relance Airflow. Voir la [fiche KOS](fiche-provenance-build-kos.md) et la [revue du portefeuille](selection-projets.md). La CLI Linux se développe en parallèle, sans bloquer cette fiche. |
| [T02 · M1 — #22](https://github.com/maishuji/tech_blog/issues/22) | Préparer un prototype vitrine en local | T00 | V4 : lancer depuis une copie de travail avec la [procédure de prévisualisation](../preview/README.md), sans hébergeur, Pi ni données privées ; ne pas imposer de migration de stack. |
| [T10 · M1 — #28](https://github.com/maishuji/tech_blog/issues/28) | Améliorer la hiérarchie visuelle du prototype | T02 | Revoir la présentation du profil et de la fiche en conservant V3. Prévoir une version anglaise séparément. Ne dépend pas de l’essai humain de T03. |
| [T03 · M1 — #24](https://github.com/maishuji/tech_blog/issues/24) | Tester le parcours accueil → projet → contact | T01, T02 | V1, V3 : consigner la [recette locale](recette-vitrine-locale.md) sur mobile, au clavier, sans JS et avec un lecteur extérieur. |
| T04 · M1 | Recetter la vitrine locale et consigner les écarts | T03 | V5 : rejouer la procédure à partir d’une copie propre, archiver les preuves de recette et consigner les éventuelles anciennes URL à reprendre plus tard. |
| T05 · M2 | Définir les révisions et exporter seulement la sélection approuvée | T04 | E1, E2, E4 : tests avec marqueurs fictifs sur sources, médias, index et artefacts ; échec fermé. |
| T06 · M2 | Permettre la lecture par format et sujet | T05 | E3 : article, note et dépêche d’exemple, navigation sans JS, rejet d’une dépêche non sourcée. |
| T07 · M2 | Tester correction, retrait et retour arrière éditorial | T05 | E2, E5 : une modification reste privée avant accord ; un rollback ne réintroduit pas le contenu retiré. |
| T08 · M3 | Collecter une source avec reprise et dédoublonnage | T06, T07 | D1, D2 : fixtures rejouables, erreur réseau simulée, aucune écriture directe vers le site. |
| T09 · M3 | Évaluer la file de relecture contre la veille manuelle | T08 | D3, D4 : corriger/rejeter sans publication implicite, relever le coût de relecture, décider de la suite. |

## Règle de contribution : issue avant PR

1. Ouvrir ou retrouver l’issue dans [maishuji/tech_blog](https://github.com/maishuji/tech_blog/issues) **avant de commencer la branche de livraison**, y compris pour la documentation. Utiliser le [modèle d’issue](../.github/ISSUE_TEMPLATE/livraison.md) : résultat, dépendances, PRD et critères, ADR si décision durable, exclusions, preuve attendue. Ne pas copier de notes privées dans un ticket.
2. Une branche ciblée selon [les conventions du dépôt](../AGENTS.md), par exemple `docs/<numero>-cadrage`. Une PR porte un résultat relisible. Ne pas mélanger le cadrage avec une migration d’outillage en cours.
3. Remplir le [modèle de PR](../.github/pull_request_template.md). Remplacer son exemple par le numéro **réel** : `Closes #<numéro>` pour la PR finale vers la branche par défaut, `Refs #<numéro>` pour une PR partielle. Pour une branche d’intégration intermédiaire, vérifier la liaison dans *Development* et la clôture lors de l’intégration finale. Une PR sans issue existante ne doit pas être fusionnée ; c’est une règle de revue, pas un contrôle CI déjà installé.
4. À la revue, comparer la preuve aux critères identifiés. Si le besoin change, amender le PRD dans l’issue ; si une décision acceptée change, ajouter un ADR qui remplace le précédent. Fermer seulement après validation du résultat ; ouvrir une autre issue pour le périmètre différé.

**En cours :** [#16](https://github.com/maishuji/tech_blog/issues/16) suit le cadrage. Après sa revue, ouvrir T01 pour la fiche projet et T02 pour le prototype local. Préparer une issue distincte pour la mise en ligne quand elle redevient prioritaire. Ni la refonte du site ni la création de toutes les issues futures ne sont nécessaires pour ce premier passage.
