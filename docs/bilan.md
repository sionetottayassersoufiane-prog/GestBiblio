# Répétition du 21 décembre

## Résultats locaux

Le menu appelait membres.modifier alors que la version des membres examinée au commit aa05996 ne proposait pas cette fonction. Sur 36 tests, trois se terminaient en erreur et un échouait. La correction locale modifie le nom sur la fiche active en gardant son numéro. Un nom vide est refusé.

Après correction, les 36 tests passent et les 12 scénarios sur données fictives réussissent. Le nouveau test dans tests/test_parcours_console.py crée deux personnes appelées Awa, renomme la seconde Aya et lui prête un livre. À la réouverture, le prêt reste associé au numéro 2. Sur deux livres, le taux passe de 50 % à 0 % après retour.

Cette copie réunit plusieurs branches et reprend pour essai des éléments des propositions fermées 23, 32 et 40. La correction et le nouveau test ont été préparés avec Codex. Ne remplacez pas le dépôt par le ZIP. Comparez chaque changement avec la branche concernée et gardez l’historique.

## Vérifications proposées

**Doriane** peut comparer la correction avec sa branche Membres et vérifier avec deux homonymes que seule la bonne fiche change. Elle peut ensuite expliquer son choix dans sa proposition et compléter le guide avec les étapes réellement essayées.

**Nandja** peut tenter un second prêt du même livre puis vérifier les retards le jour de l’échéance et le lendemain. Il reste à vérifier que le retour rend bien le livre disponible.

**Cédric** peut reprendre la grille de la proposition 25, comparer les résultats attendus aux observations et contrôler les statistiques des propositions 39 et 41. Pour chaque anomalie, noter la saisie, le résultat observé et le résultat attendu.

**Soufiane** peut vérifier les livres avec Nandja, répartir les cartes sans responsable et organiser les revues. Pour chaque carte, garder le lien vers la branche et la proposition correspondante. Attendre la revue d’un autre membre et la fusion dans main avant de la déclarer terminée.

## Avant le rendu

Au dernier relevé, 4 propositions étaient fusionnées, 31 ouvertes et 7 fermées sans fusion. Le sujet demande par personne 10 commits utiles, 3 propositions fusionnées et 3 revues commentées. Vérifier aussi une contribution extérieure au responsable sur chaque module, les quatre accords sur la charte, la rotation des rôles et la coévaluation.

Faire essayer le programme par une personne et consigner ses remarques. Vérifier les étiquettes et les responsables sur Trello, puis expliquer en commentaire les cartes encore ouvertes. Relancer les tests depuis une copie propre de main, vérifier les accès du professeur aux deux espaces et publier la version v1.0 après validation.
