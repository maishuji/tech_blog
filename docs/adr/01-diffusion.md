# ADR-01 — Découpler la consultation du Raspberry Pi

**Statut : accepté le 27 décembre 2026 par le propriétaire** ([issue #48](https://github.com/maishuji/tech_blog/issues/48)). La mise en ligne reste à faire. Portée : [PRD-01](../prd/01-vitrine.md). Décideur : propriétaire. Origine : [analyse de la stack](../analyse-stack.md).

**Contexte.** Le site fonctionne localement selon son auteur. Le Pi est souvent éteint ; Django 4.2 n’est plus maintenu. La consultation d’une fiche projet ne nécessite ni session ni base en ligne.

**Choix.** Construire une version HTML/CSS à partir des seuls contenus destinés à la diffusion. Servir l’artefact sur un hôte HTTPS indépendant du Pi. Conserver les URL utiles et un artefact de repli vérifié.

**Hébergeur et domaine.** Cloudflare (Workers, fichiers statiques), à l’adresse `https://qcartier.dev`. Le domaine utilise déjà les serveurs DNS de Cloudflare, et les [requêtes vers des fichiers statiques y sont gratuites et illimitées](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/). `data.qcartier.dev`, servi par le Raspberry Pi, ne change pas. Générateur : celui de `scripts/preview-portfolio.py`, à compléter par une commande qui écrit le site dans un dossier.

**Conditions avant la mise en ligne.**

1. Une commande produit le site complet dans un dossier, avec un test.
2. La version en ligne ne contient aucun exemple fictif : la rubrique Publications est absente tant qu’aucun texte réel n’est approuvé.
3. Le résultat est vérifié sur une adresse de prévisualisation, ainsi que le retour à une version précédente.
4. Le propriétaire approuve la mise en ligne et relie le domaine.

**Ancien blog Django.** Il n’est pas publié : ses textes importés n’ont pas d’état brouillon et n’ont pas été relus pour une diffusion. Un texte n’est repris qu’après approbation individuelle, selon l’[ADR-02](02-publication.md).

**État opérationnel.** L’ancien déploiement EC2 a été retiré et est déprécié. Les workflows EC2 et Raspberry Pi sont désactivés sur GitHub ; Django CI reste active. Les instructions existantes sont historiques : une remise en ligne demandera une décision et une validation explicites.

**Alternatives.** Un Django maintenu avec rendu serveur est préférable si l’édition web ou des comptes privés sont indispensables dès le lancement ; il impose exploitation et sauvegardes. Une réécriture Rust SSR reconstruirait des fonctions existantes sans bénéfice mesuré. Un générateur écrit en Rust reste compatible avec le choix statique, sans être une exigence.

**Coût accepté.** Nouvelle livraison pour une correction, filtres prégénérés, pas de formulaire dynamique au lancement. Ne pas faire tourner deux chaînes éditoriales concurrentes. Si la reprise des données ou des URL échoue, rester en préproduction.

**Réexamen.** Si un parcours essentiel exige des droits par lecteur ou une édition web, comparer un Django à jour sur un hôte permanent au coût de l’hybride. Si cet ADR est remplacé, lier son successeur sans effacer le motif initial.
