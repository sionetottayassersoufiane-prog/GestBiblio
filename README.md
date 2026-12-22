# GestBiblio

GestBiblio est une application Python en console destinée à la gestion d'une bibliothèque. Elle permet de gérer le catalogue des livres, les membres, les emprunts et les statistiques. Les données sont enregistrées localement et restent disponibles après la fermeture du programme.

## 1. Installation

Il faut disposer de Python 3.10 ou d'une version plus récente.

1. Récupère le dépôt GitHub :
   ```console
   git clone https://github.com/sionetottayassersoufiane-prog/GestBiblio.git
   ```
2. Entre dans le dossier du projet :
   ```console
   cd GestBiblio
   ```
3. Vérifie que Python est installé :
   ```console
   python --version
   ```

Sous Windows, si `python` n'est pas reconnu, essaie `py`. Sous macOS ou Linux, essaie `python3`.

Aucune bibliothèque externe n'est nécessaire pour lancer l'application : elle utilise les modules de Python.

## 2. Vérifier le projet et démarrer l'application

Avant la première utilisation, ouvre un terminal dans le dossier du projet et exécute :

```console
python verifier.py
python recette25.py
```

- `verifier.py` lance les tests automatisés du dossier `tests`.
- `recette25.py` vérifie douze scénarios sur des données temporaires et fictives.

Pour démarrer l'application :

```console
python main.py
```

Le menu principal s'affiche :

```text
GESTBIBLIO
1 Livres
2 Membres
3 Emprunts
4 Statistiques
0 Quitter
```

Saisis le numéro de la rubrique souhaitée, puis valide. Dans un sous-menu, le choix `0` permet de revenir au menu principal. Dans le menu principal, `0` ferme l'application.

## 3. Utiliser les rubriques

### 3.1. Livres

Choisis `1 Livres`. Les actions disponibles sont :

| Choix | Action | Utilisation |
| --- | --- | --- |
| 1 | Catalogue | Afficher les livres actifs. |
| 2 | Chercher | Rechercher un titre ou un auteur avec un mot ou une partie du nom. La recherche ne dépend pas des majuscules et minuscules. |
| 3 | Ajouter | Saisir le titre et l'auteur du livre. Le numéro attribué s'affiche. |
| 4 | Modifier | Saisir le numéro du livre, puis son nouveau titre et son nouvel auteur. |
| 5 | Retirer | Saisir le numéro du livre et confirmer en tapant `oui`. |

Les champs titre et auteur sont obligatoires. Un livre qui possède un emprunt en cours ne peut pas être retiré.

### 3.2. Membres

Choisis `2 Membres`. Les actions disponibles sont :

| Choix | Action | Utilisation |
| --- | --- | --- |
| 1 | Liste | Afficher les membres inscrits et actifs. |
| 2 | Inscrire | Saisir le nom du membre. Son numéro est affiché. |
| 3 | Modifier | Saisir le numéro du membre, puis son nouveau nom. |
| 4 | Désinscrire | Saisir le numéro du membre et confirmer en tapant `oui`. |

Le nom est obligatoire. Plusieurs membres peuvent avoir le même nom : il faut donc toujours utiliser leur numéro pour sélectionner la bonne fiche. Un membre qui possède un emprunt en cours ne peut pas être désinscrit.

### 3.3. Emprunts

Choisis `3 Emprunts`. Les actions disponibles sont :

| Choix | Action | Utilisation |
| --- | --- | --- |
| 1 | Prêts en cours | Afficher les emprunts qui n'ont pas encore été rendus. |
| 2 | Retards | Afficher les emprunts dont l'échéance est dépassée. |
| 3 | Prêter | Saisir le numéro du livre, le numéro du membre, la date de début et la date d'échéance. |
| 4 | Enregistrer un retour | Saisir le numéro de l'emprunt et la date réelle du retour. |

Les dates doivent respecter le format `AAAA-MM-JJ`, par exemple `2026-12-22`. L'échéance ne peut pas être antérieure au début du prêt. Un livre déjà emprunté ne peut pas être prêté une deuxième fois avant son retour.

### 3.4. Statistiques

Choisis `4 Statistiques`. La rubrique affiche :

- les livres les plus empruntés ;
- les membres actifs ayant effectué le plus d'emprunts ;
- le taux d'occupation du catalogue.

Saisis `1` pour actualiser l'affichage ou `0` pour revenir au menu principal. Les emprunts rendus restent pris en compte dans les classements historiques. Le taux d'occupation correspond à la part des livres actifs qui sont actuellement empruntés.

## 4. Exemple : effectuer un emprunt et enregistrer le retour

Pour découvrir le fonctionnement, utilise uniquement des données fictives.

1. Dans **Livres**, choisis `3 Ajouter`. Saisis le titre `Une si longue lettre` et l'autrice `Mariama Bâ`. Note le numéro du livre affiché.
2. Reviens au menu principal avec `0`. Dans **Membres**, choisis `2 Inscrire`. Saisis `Awa` et note le numéro du membre.
3. Reviens au menu principal, puis ouvre **Emprunts**. Choisis `3 Prêter` et saisis les deux numéros, une date de début et une échéance ultérieure au format `AAAA-MM-JJ`.
4. Note le numéro de l'emprunt affiché. Dans **Emprunts**, choisis `1 Prêts en cours` pour vérifier qu'il apparaît.
5. Ferme l'application avec `0`, puis relance-la avec `python main.py`. Le prêt doit toujours apparaître : les données sont conservées.
6. Dans **Emprunts**, choisis `4 Enregistrer un retour`. Saisis le numéro de l'emprunt et la date réelle du retour.
7. Ouvre **Statistiques** pour consulter les résultats actualisés. Le prêt rendu reste dans l'historique, mais il n'est plus compté comme un prêt en cours.

## 5. Conservation et sauvegarde des données

L'application enregistre les données dans trois fichiers JSON placés dans le dossier `data` :

- `livres.json` : les livres ;
- `membres.json` : les membres ;
- `emprunts.json` : les emprunts et leur historique.

Le dossier est créé automatiquement lors du premier enregistrement. La variable d'environnement `GESTBIBLIO_DATA` permet de choisir un autre dossier de données.

Pour effectuer une sauvegarde, ferme d'abord l'application, puis copie ensemble les trois fichiers JSON. Pour restaurer une sauvegarde, remplace les trois fichiers par ceux d'une même sauvegarde. Ne publie jamais ces fichiers sur GitHub : ils peuvent contenir des informations sur les membres.

L'application est prévue pour un seul processus à la fois. Évite donc de lancer plusieurs sessions qui utiliseraient simultanément le même dossier de données.

## 6. Équipe et documentation

La répartition des modules est la suivante :

- Soufiane : livres ;
- Nandja : emprunts ;
- Cédric : statistiques ;
- Doriane : membres.

La répartition et la rotation des rôles sont précisées dans la [charte de l'équipe](docs/charte.md). Pour les contrôles, consulte le [plan de recette](docs/recette.md) et le [bilan des tests](docs/bilan.md). En cas de problème, consulte la [fiche de dépannage](docs/depannage.md).

Le suivi des tâches du projet est disponible sur le [tableau Trello de GestBiblio](https://trello.com/b/1GdPcESU).
