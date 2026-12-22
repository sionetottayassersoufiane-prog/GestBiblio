# GestBiblio

Cette version de travail rassemble les quatre modules pour une répétition locale. Elle contient des changements qui attendent encore une revue sur [GitHub](https://github.com/sionetottayassersoufiane-prog/GestBiblio). Le suivi se fait sur [Trello](https://trello.com/b/1GdPcESU).

## Premier essai

Décompresse le dossier et ouvre un terminal dans le dossier qui contient main.py. Utilise Python 3.10 ou plus récent. Toutes les bibliothèques nécessaires sont incluses avec Python. Sous Windows, si python est introuvable, essaie py.

Lance les tests des quatre modules avec `python verifier.py`. Lance ensuite les douze scénarios avec `python recette25.py`. Les tests utilisent des dossiers temporaires.

Ouvre le menu avec `python main.py`. Choisis 1 pour ajouter un livre, puis 2 dans le menu principal pour inscrire une personne. Note les deux numéros. Dans la rubrique 3, enregistre un prêt avec ces numéros et des dates au format AAAA-MM-JJ. Quitte avec 0 puis relance le programme. Vérifie le prêt, enregistre le retour et consulte les statistiques dans la rubrique 4.

## Répartition

Soufiane développe le catalogue et aide Nandja sur les emprunts. Cédric développe les statistiques et Doriane gère les membres.

## Rotation proposée dans la [charte](docs/charte.md)

Les rôles changent quand toutes les cartes du jalon sont terminées. Au point suivant, on confirme le passage de relais et on choisit les prochaines cartes. Les responsables des modules restent les mêmes.

Au jalon 1, Soufiane coordonne, Nandja intègre, Cédric vérifie la qualité et Doriane tient la documentation.

Au jalon 2, Doriane coordonne, Soufiane intègre, Nandja vérifie la qualité et Cédric tient la documentation.

Au jalon 3, Cédric coordonne, Doriane intègre, Soufiane vérifie la qualité et Nandja tient la documentation.

Au jalon 4, Nandja coordonne, Cédric intègre, Doriane vérifie la qualité et Soufiane tient la documentation.

## Données

Ouvre une seule session à la fois. Avant une démonstration, ferme le programme et copie le dossier data si tu veux garder tes essais. Si un fichier est illisible, conserve une copie du dossier puis restaure ensemble les trois fichiers JSON depuis la même sauvegarde. Évite de publier les données sur GitHub.

Consulte [le bilan et les vérifications à faire](docs/bilan.md) avant toute intégration et la [fiche de dépannage du bibliothécaire](docs/depannage.md) en cas d'incident.
