# GestBiblio

GestBiblio est une application Python en console qui permet au bibliothécaire de gérer les livres, les membres, les emprunts et les statistiques. Les données sont conservées localement après la fermeture du programme.

## Installation et vérification

Décompresse le projet, puis ouvre un terminal dans le dossier qui contient `main.py`. Python 3.10 ou une version plus récente est nécessaire.

Vérifie Python :

```console
python --version
```

Sous Windows, si la commande `python` n'est pas reconnue, essaie `py`. Sur macOS ou Linux, utilise `python3` si nécessaire.

Avant d'utiliser l'application, lance les contrôles :

```console
python verifier.py
python recette25.py
```

La première commande exécute les tests automatisés dans un dossier temporaire. La seconde rejoue douze scénarios sur des données fictives. Pour ouvrir l'application :

```console
python main.py
```

## Découvrir les menus

Le menu principal propose quatre rubriques :

| Rubrique | Actions |
| --- | --- |
| **1 Livres** | 1 Catalogue, 2 Chercher, 3 Ajouter, 4 Modifier, 5 Retirer |
| **2 Membres** | 1 Liste, 2 Inscrire, 3 Modifier, 4 Désinscrire |
| **3 Emprunts** | 1 Prêts en cours, 2 Retards, 3 Prêter, 4 Enregistrer un retour |
| **4 Statistiques** | Livres les plus empruntés, membres les plus actifs et taux d'occupation |

Dans chaque sous-menu, le choix **0** revient au menu précédent. Depuis le menu principal, **0** ferme l'application.

## Effectuer un premier emprunt

Utilise uniquement des données fictives pour cet essai.

1. Dans **Livres**, choisis **3 Ajouter**. Saisis le titre « Une si longue lettre » et l'autrice « Mariama Bâ ». Note le numéro affiché, puis reviens au menu principal avec **0**.
2. Dans **Membres**, choisis **2 Inscrire**. Saisis « Awa » et note le numéro du membre. Deux personnes peuvent porter le même nom : utilise toujours le numéro pour distinguer leurs fiches.
3. Dans **Emprunts**, choisis **3 Prêter**. Saisis le numéro du livre, celui du membre, la date du début et une échéance ultérieure. Les dates doivent respecter le format `AAAA-MM-JJ`.
4. Reviens au menu principal avec **0**, ferme l'application avec **0**, puis relance `python main.py`. Dans **Emprunts**, choisis **1 Prêts en cours** pour retrouver le prêt enregistré.
5. Dans **Emprunts**, choisis **4 Enregistrer un retour**. Saisis le numéro du prêt et la date réelle du retour.
6. Reviens au menu principal, ouvre **Statistiques** et choisis **1 Actualiser**. Avec un seul exemplaire actif, le taux d'occupation passe à 100 % pendant le prêt, puis revient à 0 % après le retour. Le prêt rendu reste conservé dans l'historique.

Un livre déjà prêté ne peut pas être prêté une seconde fois avant son retour. Un livre ou un membre associé à un prêt ouvert ne peut pas être retiré.

## Conserver les données

Les collections sont enregistrées dans les fichiers `livres.json`, `membres.json` et `emprunts.json`, dans le dossier `data` créé par l'application. La variable d'environnement `GESTBIBLIO_DATA` permet d'utiliser volontairement un autre dossier.

Une seule personne doit ouvrir l'application à la fois. Pour sauvegarder les données, ferme le programme puis copie ensemble les trois fichiers JSON. Si une lecture échoue, conserve les fichiers en l'état et restaure les trois collections depuis une même sauvegarde. Ne publie jamais les fichiers contenant les données des membres.

## Équipe et documentation

- Soufiane travaille sur les livres et accompagne Nandja sur les emprunts.
- Nandja travaille sur les emprunts.
- Cédric travaille sur les statistiques.
- Doriane travaille sur les membres.

La répartition et la rotation des rôles sont décrites dans la [charte de l'équipe](docs/charte.md). Pour les vérifications, consulte le [plan de recette](docs/recette.md) et le [bilan des tests](docs/bilan.md). En cas d'incident, suis la [fiche de dépannage](docs/depannage.md).

Le suivi des tâches se fait sur le [tableau Trello de GestBiblio](https://trello.com/b/1GdPcESU).
