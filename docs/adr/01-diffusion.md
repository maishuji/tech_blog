# ADR-01 — Découpler la consultation du Raspberry Pi

**Statut : proposé pour une mise en ligne ultérieure.** Ce choix ne conditionne pas le prototype ni la recette locale. Portée : [PRD-01](../prd/01-vitrine.md). Décideur : propriétaire. Origine : [analyse de la stack](../analyse-stack.md).

**Contexte.** Le site fonctionne localement selon son auteur. Le Pi est souvent éteint ; Django 4.2 n’est plus maintenu. La consultation d’une fiche projet ne nécessite ni session ni base en ligne.

**Choix proposé.** Construire une version HTML/CSS à partir des seuls contenus destinés à la diffusion. Servir l’artefact sur un hôte HTTPS indépendant du Pi. Conserver les URL utiles et un artefact de repli vérifié. Le choix du générateur et de l’hébergeur reste ouvert jusqu’au test de prévisualisation, coût et restauration compris.

**État opérationnel.** L’ancien déploiement EC2 a été retiré et est déprécié. Les workflows EC2 et Raspberry Pi sont désactivés sur GitHub ; Django CI reste active. Les instructions existantes sont historiques : une remise en ligne demandera une décision et une validation explicites.

**Alternatives.** Un Django maintenu avec rendu serveur est préférable si l’édition web ou des comptes privés sont indispensables dès le lancement ; il impose exploitation et sauvegardes. Une réécriture Rust SSR reconstruirait des fonctions existantes sans bénéfice mesuré. Un générateur écrit en Rust reste compatible avec le choix statique, sans être une exigence.

**Coût accepté.** Nouvelle livraison pour une correction, filtres prégénérés, pas de formulaire dynamique au lancement. Ne pas faire tourner deux chaînes éditoriales concurrentes. Si la reprise des données ou des URL échoue, rester en préproduction.

**Réexamen.** Si un parcours essentiel exige des droits par lecteur ou une édition web, comparer un Django à jour sur un hôte permanent au coût de l’hybride. Pour accepter cet ADR, consigner date, issue et décision du propriétaire ; s’il est remplacé, lier son successeur sans effacer le motif initial.
