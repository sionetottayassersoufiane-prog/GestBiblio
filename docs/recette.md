# Comment vérifier GestBiblio

On part d'un dossier de données fictives (jamais les vraies données). Pour chaque essai, relever le commit, la commande, les données de départ et le résultat obtenu. En cas d'écart, indiquer la carte de correction et refaire le même essai après la fusion.

| Module | Essai | Résultat attendu | Résultat observé |
| --- | --- | --- | --- |
| Livres | Ajouter deux exemplaires du même titre, chercher l'auteur en majuscules | Deux numéros différents et deux résultats | À noter |
| Livres | Saisir un titre vide | Refus (ValueError), aucune création | À noter |
| Membres | Inscrire deux homonymes puis retirer le second | Le premier reste actif et garde son numéro | À noter |
| Membres | Inscrire un nom composé uniquement d'espaces | Refus, aucune création | À noter |
| Membres | Retirer un membre qui a encore un prêt | Refus et historique intact | À noter |
| Emprunts | Prêter un exemplaire disponible et le rendre le jour prévu | Un prêt fermé, aucun retard | À noter |
| Emprunts | Prêter deux fois le même exemplaire, ou inverser les dates | Refus sans écriture | À noter |
| Emprunts | Échéance aujourd'hui, contrôle le jour même puis le lendemain | Retard le lendemain uniquement | À noter |
| Statistiques | Prêter un livre sur deux puis le rendre | Taux de 50 % puis 0 %, le prêt reste compté | À noter |
| Statistiques | Ouvrir un catalogue vide | Taux nul, classements vides | À noter |
| Stockage | Relancer après avoir créé le titre Été | Le titre et le numéro sont conservés | À noter |
| Stockage | Lire un fichier JSON tronqué (sur une copie) | Erreur explicite, fichier inchangé | À noter |

## Compte rendu à conserver pour chaque essai

Pour que le tableau constitue une preuve de recette, compléter chaque ligne avec :

- **Date et responsable** : quand et par qui l'essai a été exécuté.
- **Version testée** : branche et SHA du commit.
- **Commande ou parcours** : commande exacte ou choix saisis dans le menu.
- **Données de départ** : uniquement des données fictives, avec les numéros utiles.
- **Résultat attendu et observé** : valeurs ou message exact, pas seulement « OK ».
- **Conclusion** : réussi, échoué ou bloqué ; en cas d'échec, référence de la carte de correction.

Ne pas confondre un test automatisé réussi avec une recette manuelle. Les deux apportent des preuves différentes. Refaire les tests sur main après les fusions et conserver leur sortie dans le dossier de remise. Ne jamais joindre les vrais fichiers JSON de la bibliothèque.
