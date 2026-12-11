# PRD-01 — Une vitrine utilisable pendant une candidature

Statut : proposé. Responsable de la recette : propriétaire du site. [Plan et tickets](../plan-produit.md) · [arbitrage de diffusion](../adr/01-diffusion.md).

**Problème.** Aujourd’hui, la racine présente des billets. Une personne qui reçoit le lien depuis un CV doit au contraire pouvoir comprendre le métier exercé, examiner une réalisation et prendre contact sans connaître le blog.

**Parcours prioritaire.** Accueil → problème technique résolu → preuve consultable → contact. La veille reste visible, mais ne pousse pas les projets sous une longue liste d’articles. Pour une cible plateforme, présenter en premier la provenance d’un build KOS ; pour une cible data, présenter une relance Airflow. Garder la CLI Linux pour une fiche ultérieure après démo partageable ; ne pas attendre une deuxième fiche pour lancer. La [sélection de projets](../selection-projets.md) explique ce choix.

| ID | Exigence et preuve de recette |
| --- | --- |
| V1 | Depuis l’accueil, une personne extérieure identifie le domaine, ouvre une étude de cas et trouve le contact sans instruction. Recueillir ses éventuels points de blocage. |
| V2 | Au moins une fiche relue distingue problème, contribution personnelle, décision, résultat, limite et lien vers une preuve accessible sans compte. Aucune affirmation d’adoption ou de support matériel sans preuve. |
| V3 | À 360 px, sans JS et au clavier : navigation, fiche et contact accessibles, focus visible, pas de défilement horizontal de page. Vérifier aussi un grand écran. |
| V4 | L’accueil et la fiche se consultent en local avec une procédure documentée, sans Raspberry Pi, hébergement ni données éditoriales privées. |
| V5 | Depuis une copie propre, rejouer la procédure locale et vérifier tous les liens du parcours, dont les preuves publiques. Consigner les écarts et, si nécessaire, les URL historiques à traiter lors d’une future mise en ligne. |

**Hors V1 :** recherche plein texte, commentaires, espace membre, formulaire SMTP et réécriture du backend. Un moyen de contact public choisi par l’auteur suffit. Le déploiement, le domaine, HTTPS, les redirections en production et le retour arrière relèvent d’un futur jalon ; ils ne sont pas requis pour la recette locale.

**Langue :** prévoir au minimum une version anglaise des pages de la vitrine. La traduction et son contrôle éditorial feront l’objet d’une tranche séparée ; ils ne bloquent pas la première itération visuelle locale.
