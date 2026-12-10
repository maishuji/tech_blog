# PRD-03 — Transformer un flux de veille en propositions de dépêches

Statut : proposé, après validation du circuit manuel. [Plan et tickets](../plan-produit.md) · [frontière de publication](../adr/02-publication.md).

**Hypothèse.** Détecter et trier les nouveautés d’une seule source autorisée fait gagner du temps sans dégrader la pertinence. Le produit est une file courte à relire, pas un volume maximal de textes générés.

**Premier parcours.** Un job différable collecte un flux RSS ; l’auteur voit titre, URL canonique, source, dates, proposition de résumé et raison de sélection. Il peut comparer à l’original, corriger, approuver une révision ou rejeter. Le collecteur ne dispose pas des droits de publication. Pas de service payant ou de transfert de brouillons à un modèle externe par défaut.

| ID | Exigence et preuve de recette |
| --- | --- |
| D1 | Deux lectures d’un même flux de test produisent un seul candidat par élément. Une mise à jour conserve provenance et historique sans écraser un rejet ou publier une nouvelle version. |
| D2 | Flux indisponible ou invalide : signaler l’échec sans effacer l’état précédent. Rejouer après interruption sans doublon ; le site public reste consultable pendant la panne. |
| D3 | Une proposition conserve source, dates et lien vers l’original. Seule la révision relue et approuvée peut suivre le circuit du PRD-02. Un résumé inventant un fait est corrigé ou écarté ; aucune publication automatique. |
| D4 | Pendant un essai d’une semaine, relever candidats, doublons, rejets, corrections et minutes de relecture par dépêche retenue. Comparer à une sélection manuelle de la même source ; si le gain est absent, garder le circuit manuel plutôt qu’ajouter des sources. |

**Non-objectifs :** aspiration générale du Web, plateforme Airflow obligatoire, entraînement de modèle, décision de publication déléguée à l’IA. Avant le pilote : choisir une source dont les conditions permettent l’usage prévu et définir avec l’auteur le budget de relecture acceptable.
