# Contrôle avant remise

Le 28 décembre, on vise 18 h à Ouagadougou. La limite est fixée à 23 h 59. Soufiane confirme la remise uniquement après réception de la preuve de dépôt.

| Vérification | Preuve à conserver | État de préparation |
| --- | --- | --- |
| Accès du professeur | Ouverture du [dépôt](https://github.com/sionetottayassersoufiane-prog/GestBiblio) et du [tableau](https://trello.com/b/1GdPcESU) avec son compte | À confirmer |
| Contributions | Audit actualisé, trois revues commentées et trois PR fusionnées par personne, dix commits utiles, travail croisé | En cours |
| Fonctionnement | Lancer python verifier.py sur une copie propre de main, puis tester les quatre menus | À refaire après intégration |
| Installation | Contrôler le README et lancer python preparer_version.py depuis la version intégrée | Essai local uniquement |
| Version 1.0 | Vérifier que le tag pointe sur le commit testé et ouvrir le fichier téléchargé depuis la publication | À publier après validation |
| Évaluation | Chaque membre remplit sa propre fiche et suit les consignes de confidentialité | À confirmer individuellement |
| Remise | Conserver les liens réellement transmis et l’heure du dépôt | À effectuer par le chef de projet |

## Fiche individuelle de préparation

Pour chaque personne évaluée, indiquer le rôle réellement tenu, une contribution vérifiable avec son lien, un exemple d’entraide et une piste de progrès. Reporter ces éléments dans le formulaire demandé. Garder les appréciations personnelles hors du dépôt public.

## État opérationnel au 21 décembre 2026

- Les PR #36 et #46 ont reçu des commits correctifs sur leurs branches : compléter les prérequis de l'archive et placer les tests membres dans `tests/`. Les auteurs doivent vérifier ces commits et relancer les tests sur la branche intégrée.
- Les PR #44 et #45 attendent une revue indépendante ; elles ne doivent pas être auto-approuvées par leur auteur.
- La PR #43 reste le support de recette commune. Elle ne doit être déclarée prête qu'après exécution et consignation des parcours.
- Aucun résultat d'exécution CI n'est disponible pour les derniers commits correctifs. L'exécution de `python verifier.py`, de `python recette25.py` et de la recette manuelle sur `main` reste à prouver.
- Ne créer le tag v1.0 et ne publier l'archive qu'après réussite des contrôles sur un SHA précis de `main`.

Cette liste est un état de suivi, pas une attestation de validation.
