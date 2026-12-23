# Choix technologique

## Décision
Python 3 est retenu par le chef de projet, conformément au cahier des charges. La proposition Java est abandonnée.

## Outils
- Bibliothèque standard : json, pathlib, datetime et unittest.
- Git et GitHub pour le versionnement et la revue ; Trello pour le suivi.
- Aucune dépendance externe nécessaire au socle du kit Python.

## Organisation cible
main.py (menu commun), stockage.py (persistance), livres.py, membres.py, emprunts.py et stats.py (modules métier), tests/, docs/ et data/.

## Vérifications
Lancement : `python main.py`.
Tests : `python -B -m unittest discover -s tests -v`.

Ces commandes sont celles prévues par le kit. Les tests devront être exécutés sur le dépôt après intégration effective des modules. Les données réelles ne doivent pas être versionnées.

## Validation collective
Le choix du langage est confirmé par Soufiane. Les conventions d'interface et de stockage restent à approuver par les quatre membres avant le développement.

Carte Trello : https://trello.com/c/DC6vS8Us
