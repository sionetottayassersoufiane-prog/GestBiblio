# Conservation des données

Le programme utilise un seul poste à la fois. Les fichiers JSON contiennent des listes de fiches en UTF-8. Les numéros sont des entiers positifs stables. Deux exemplaires ou deux homonymes gardent des numéros distincts.

| Fichier | Champs |
| --- | --- |
| livres.json | id, titre, auteur, actif |
| membres.json | id, nom, actif |
| emprunts.json | id, livre_id, membre_id, debut, echeance, retour |

On saisit les dates au format AAAA-MM-JJ. La date limite et le retour ne précèdent pas le prêt. Un retour à null indique un prêt en cours. Le retard commence le lendemain de la date limite.

On ne prête qu’un exemplaire actif et disponible à un membre actif. Sur main au commit 0eaa245, un prêt ouvert empêche de retirer le livre. La PR #46 étend cette protection à la fiche du membre. Après intégration de la PR #46, le retrait d’un membre devra conserver ses prêts. Le classement des lecteurs actifs est déjà corrigé sur main. Les prêts restent comptés pour les livres.

Un fichier absent au premier lancement correspond à une liste vide. Une lecture invalide doit signaler une erreur sans toucher au fichier. On valide avant de remplacer le fichier par sa nouvelle version. Les tests utilisent un dossier temporaire et les données réelles restent hors du dépôt.
