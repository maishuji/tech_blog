# Recette locale de la vitrine — T03

[Issue #24](https://github.com/maishuji/tech_blog/issues/24) · [PRD-01](prd/01-vitrine.md) · [Lancer le prototype](../preview/README.md).

## Vérification technique — 11 décembre 2026

Prototype `57f6fa5` servi sur la boucle locale. Chromium `144.0.7559.96` en mode headless, JavaScript désactivé pour la page via DevTools. Vérification automatisée avec de vraies entrées clavier (`Tab` et `Entrée`), pas des clics déclenchés par le DOM.

| Contrôle | 360 × 800 | 1280 × 800 |
| --- | --- | --- |
| Parcours accueil → outillage Dreamcast → contact via les liens au clavier | Réussi | Réussi |
| Focus visible sur les liens atteints | Réussi | Réussi |
| Aucun débordement horizontal de la page, sur les trois écrans | Réussi | Réussi |

Le lien GitHub provisoire est atteignable au clavier. Cette vérification ne teste pas la possibilité d’envoyer un message, le rendu sur un téléphone physique, un autre navigateur ou un lecteur d’écran.

## Recette par un lecteur extérieur — à faire

Sans présenter le site au préalable, donner l’adresse de prévisualisation à une personne qui ne connaît pas le projet. Ne pas lui indiquer où cliquer. Lui demander :

1. Quel est le domaine de travail présenté ?
2. Quel problème la fiche KOS explique-t-elle, et où peut-on vérifier la preuve ?
3. Comment prendrait-elle contact ?

Consigner les réponses, les hésitations et le premier écran où la personne bloque. Corriger les écarts et refaire la vérification si le parcours change. **V1 reste ouvert** tant que cet essai n’a pas eu lieu. Le propriétaire a choisi l’e-mail comme canal public. LinkedIn est reporté et n’est pas requis pour la recette.
