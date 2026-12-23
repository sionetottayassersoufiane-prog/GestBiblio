# Fiche de dépannage pour le bibliothécaire

Cette fiche aide à résoudre les incidents courants sans modifier directement les données. En cas de doute, arrêter les manipulations et conserver une copie du dossier de données.

## Avant toute intervention

1. Quitter GestBiblio avec l'option **0**.
2. Copier le dossier de données dans un emplacement sûr. Par défaut, il s'agit du dossier `data` à côté des fichiers Python.
3. Ne jamais publier les fichiers JSON sur GitHub : ils peuvent contenir des informations sur les membres et leurs prêts.
4. Ne pas supprimer ni modifier un fichier JSON avec un éditeur de texte pendant que l'application est ouverte.

## Problèmes courants

| Symptôme | Cause possible | Action recommandée |
| --- | --- | --- |
| Le programme ne démarre pas | Python absent ou mauvaise version | Vérifier Python 3.10 ou plus récent avec `python --version`. Sous Windows, essayer `py --version`. |
| `No such file or directory: main.py` | Le terminal n'est pas placé dans le dossier du projet | Ouvrir le terminal dans le dossier qui contient réellement `main.py`, puis relancer `python main.py`. |
| Une rubrique affiche « indisponible » | Un module Python manque dans le dossier | Vérifier que les fichiers des modules sont présents. Ne pas créer un fichier vide pour contourner l'erreur. |
| « Numéro inconnu ou inactif » | Le numéro saisi n'existe pas ou la fiche a été retirée | Revenir à la liste, relever le numéro exact et réessayer. |
| Le prêt est refusé | Livre ou membre invalide, livre déjà emprunté, dates incorrectes | Vérifier les deux numéros, la disponibilité du livre et les dates au format AAAA-MM-JJ. |
| Un prêt apparaît en retard | La date d'échéance est dépassée et le prêt n'a pas été rendu | Vérifier l'échéance, puis enregistrer le retour réel si le livre a été rendu. Ne pas modifier le JSON. |
| Un classement est vide | Aucun prêt correspondant n'est enregistré | Vérifier les prêts dans le menu Emprunts. Un catalogue vide peut légitimement produire un classement vide. |
| Le taux d'occupation vaut 0 % | Aucun exemplaire actif n'est actuellement emprunté | Vérifier le catalogue et les prêts en cours. Un retour enregistré libère l'exemplaire. |
| « Fichier illisible » ou « Liste de fiches attendue » | JSON endommagé ou structure incorrecte | Arrêter l'application, conserver une copie du dossier et demander une restauration depuis une sauvegarde cohérente des trois fichiers. |

## Relancer et vérifier

Depuis le dossier contenant `main.py` :

1. Lancer les tests avec `python verifier.py`.
2. Si les tests passent, lancer `python main.py`.
3. Vérifier la liste des livres et des membres.
4. Vérifier les prêts en cours et les retards.
5. Consulter les statistiques et confirmer que le taux d'occupation correspond aux prêts non rendus.
6. Fermer puis relancer l'application pour vérifier que les données sont toujours présentes.

Si les tests échouent, noter le message complet, le fichier concerné et l'action juste avant l'incident. Ne pas annoncer une restauration réussie tant qu'un nouvel essai n'a pas confirmé la cohérence des données.

## Données et sauvegardes

GestBiblio utilise trois collections JSON : `livres.json`, `membres.json` et `emprunts.json`. Pour restaurer les données, utiliser les trois fichiers provenant de la même sauvegarde. Mélanger des sauvegardes de dates différentes peut rendre les numéros de livres, de membres et de prêts incohérents.

Si le dossier de données a été déplacé volontairement, la variable d'environnement `GESTBIBLIO_DATA` doit pointer vers ce dossier. En cas d'incertitude sur sa valeur, demander l'aide du responsable technique plutôt que déplacer les fichiers au hasard.
