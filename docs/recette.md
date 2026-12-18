# Comment vérifier GestBiblio

On part d’un dossier de données fictives. Cédric et Doriane peuvent comparer les résultats aux attentes ci dessous et noter les écarts sur la carte.

| Fonction | Action | Résultat attendu |
| --- | --- | --- |
| Livres | Ajouter deux exemplaires du même titre, chercher le nom de l’auteur en majuscules | Deux numéros différents et deux résultats |
| Livres | Saisir un titre vide | Refus sans création |
| Membres | Inscrire deux homonymes puis retirer le second | Le premier reste actif et garde son numéro |
| Membres | Retirer un membre qui a encore un prêt | Refus et historique intact |
| Emprunts | Prêter un exemplaire disponible et le rendre le jour prévu | Un prêt fermé, aucun retard |
| Emprunts | Prêter deux fois le même exemplaire ou inverser les dates | Refus sans écriture |
| Statistiques | Prêter un livre sur deux puis le rendre | Le taux passe de 50 % à 0 %. Le prêt reste compté |
| Statistiques | Ouvrir un catalogue vide | Taux nul, aucun classement |
| Stockage | Relancer après avoir créé le titre Été | Le titre et le numéro sont conservés |
| Stockage | Lire un fichier JSON tronqué sur une copie | Erreur explicite et fichier inchangé |

Pour chaque essai, relever le commit, la commande, les données de départ et le résultat obtenu. En cas d’écart, indiquer la carte de correction et refaire le même essai après la fusion.
