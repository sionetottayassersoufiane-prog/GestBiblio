# Répétition du 21 décembre

## Résultats locaux consignés

Le menu appelait membres.modifier alors que la version des membres examinée au commit aa05996 ne proposait pas cette fonction. Sur 36 tests, trois se terminaient en erreur et un échouait. La correction locale modifie le nom sur la fiche active en gardant son numéro. Un nom vide est refusé.

Après correction, les 36 tests passent et les 12 scénarios sur données fictives réussissent. Le nouveau test dans tests/test_parcours_console.py crée deux personnes appelées Awa, renomme la seconde Aya et lui prête un livre. À la réouverture, le prêt reste associé au numéro 2. Sur deux livres, le taux passe de 50 % à 0 % après retour.

Ces résultats sont ceux consignés lors de la répétition locale du 21 décembre ; ils ne constituent pas une exécution effectuée sur la branche main. La copie de test rassemble plusieurs propositions et reprend pour essai des éléments des PR fermées 23, 32 et 40. Ne remplacez pas le dépôt par le ZIP. Comparez chaque changement avec la branche concernée et gardez l'historique.

## Rejouer les vérifications

Depuis la racine du projet, dans un environnement Python 3.10 ou plus récent :

1. Exécuter `python verifier.py` pour lancer les tests unitaires dans un dossier temporaire.
2. Exécuter `python recette25.py` pour rejouer les scénarios fonctionnels sur des données fictives.
3. Exécuter `python main.py` et répéter le parcours de prêt, fermeture, redémarrage, retour et consultation des statistiques.
4. Conserver la sortie complète des commandes, le SHA du commit testé et la date de l'essai.
5. Refaire les vérifications après chaque fusion sur main, car la réussite sur une branche d'intégration ne garantit pas celle de main.

La matrice détaillée des cas et des résultats à renseigner se trouve dans [la recette fonctionnelle](recette.md).

## Corrections et contrôles à suivre

- Vérifier que les quatre modules et le menu sont présents dans la version de main utilisée pour la remise.
- Confirmer que la modification d'un membre conserve son numéro et que l'historique des prêts reste associé au bon membre.
- Confirmer qu'un livre déjà prêté ne peut pas être emprunté une seconde fois avant son retour.
- Vérifier que le retour libère le livre sans supprimer l'historique.
- Vérifier que le taux d'occupation est calculé sur les exemplaires actifs et les prêts non rendus.
- Refaire le parcours complet après redémarrage depuis une copie propre du dépôt.

Une anomalie doit être consignée avec le scénario, les données fictives utilisées, le résultat attendu, le résultat observé et le commit concerné. Ne pas marquer un cas comme réussi sans preuve d'exécution.

## Jalon 3, intégration

Cédric organise l'essai et vérifie que chacun teste un module développé par un autre. Par exemple, Cédric peut tester les membres, Doriane les livres, Soufiane les emprunts et Nandja les statistiques.

Doriane intègre les propositions approuvées après une relecture indépendante. Soufiane vérifie les résultats des tests et les avis avant la clôture des cartes. Nandja note les étapes pour reproduire le parcours et le lien vers la proposition qui explique le conflit résolu.

On passe au jalon suivant une fois toutes les cartes terminées et les tests réussis sur main.

## Jalon 4, finalisation

Nandja coordonne la remise et les fiches de coévaluation. Cédric intègre les dernières corrections approuvées et prépare la version. Doriane vérifie la qualité depuis une installation propre. Soufiane met à jour le README et rassemble les liens utiles pour la soutenance.

## Avant le rendu

Le sujet demande par personne 10 commits utiles, 3 propositions fusionnées et 3 revues commentées. Vérifier aussi une contribution extérieure au responsable sur chaque module, les quatre accords sur la charte, la rotation des rôles et la coévaluation.

Faire essayer le programme par une personne et consigner ses remarques. Vérifier les étiquettes et les responsables sur Trello, puis expliquer en commentaire les cartes encore ouvertes. Relancer les tests depuis une copie propre de main, vérifier les accès du professeur aux deux espaces et publier la version v1.0 après validation.
