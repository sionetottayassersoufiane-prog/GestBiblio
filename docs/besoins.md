# Besoins fonctionnels de GestBiblio

## Périmètre
GestBiblio est une application console Python destinée au bibliothécaire. Elle fonctionne sur un poste local, avec un seul processus à la fois. Elle ne prévoit ni serveur, ni compte lecteur, ni publication de données personnelles.

## Parcours du bibliothécaire
| Module | Actions attendues |
|---|---|
| Livres | Ajouter, corriger, retirer, lister et rechercher un exemplaire par titre ou auteur. |
| Membres | Inscrire une personne, modifier sa fiche, la désinscrire et consulter la liste. |
| Emprunts | Enregistrer un prêt avec les identifiants du livre et du membre, consulter les prêts ouverts et en retard, enregistrer un retour. |
| Statistiques | Classer les livres empruntés et les membres actifs, afficher la part du catalogue en prêt. |

## Scénario de référence
1. Créer un exemplaire et inscrire un membre.
2. Enregistrer le prêt avec leurs identifiants et une date d'échéance.
3. Relancer l'application et retrouver les données.
4. Enregistrer le retour ; vérifier la disponibilité du livre et les statistiques.
5. Retirer une fiche après retour sans effacer les anciens prêts.

## Contraintes et validation
- Refuser un double prêt du même exemplaire ainsi qu'un retrait pendant un prêt ouvert.
- Refuser les saisies invalides sans perdre les données.
- Conserver les identifiants et l'historique ; utiliser trois fichiers JSON locaux en UTF-8.
- Ne pas écraser un fichier corrompu sans décision de restauration.
- Vérifier les quatre parcours avec Doriane ; les critères de recette seront détaillés dans la carte dédiée de Cédric.

Carte Trello : https://trello.com/c/DrShc2Nf
