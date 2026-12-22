# Modèle de données de GestBiblio

Proposition à valider avec Nandja et l'équipe. [Carte Trello](https://trello.com/c/KYIFmhHm).

```mermaid
erDiagram
    LIVRE ||--o{ EMPRUNT : concerne
    MEMBRE ||--o{ EMPRUNT : effectue
    LIVRE {
        int id PK
        string titre
        string auteur
        boolean actif
    }
    MEMBRE {
        int id PK
        string nom
        boolean actif
    }
    EMPRUNT {
        int id PK
        int livre_id FK
        int membre_id FK
        date debut
        date echeance
        date retour
    }
```

## Persistance

Chaque fichier du dossier data contient une liste JSON UTF-8 :
- livres.json : id, titre, auteur, actif ;
- membres.json : id, nom, actif ;
- emprunts.json : id, livre_id, membre_id, debut, echeance, retour.

Les dates sont au format ISO 8601 (AAAA-MM-JJ). Un retour absent est représenté par null. Exemple de prêt : 

```json
{"id": 1, "livre_id": 1, "membre_id": 1, "debut": "2026-12-16", "echeance": "2026-12-23", "retour": null}
```

## Invariants à valider

- Identifiants uniques, immuables et non réutilisés.
- Chaque emprunt référence un livre et un membre existants.
- Un livre et un membre doivent être actifs avant un prêt.
- Au plus un prêt ouvert par livre ; disponibilité dérivée de l'absence de prêt ouvert.
- L'échéance et le retour ne précèdent pas le début.
- Le retrait logique conserve l'historique et est interdit pendant un prêt ouvert.
- Un refus métier ne modifie aucun fichier.
- Un fichier absent au démarrage représente une liste vide ; un fichier corrompu est signalé sans écrasement.

## Calcul du prochain numéro

Chaque collection commence à 1. Pour ajouter une fiche, on prend le plus grand identifiant de la collection, y compris les fiches inactives, et on ajoute 1. Par exemple, si les livres 1 et 2 existent et que le livre 2 a été retiré, le prochain livre reçoit le numéro 3. On conserve ainsi les références des anciens prêts.

## Contrôles attendus

| Cas | Résultat |
|---|---|
| Retrait après retour | Historique conservé |
| Double prêt du même exemplaire | Refus |
| Date limite antérieure au prêt | Refus |
| Catalogue vide | Taux d'occupation à 0 % |

Ce modèle est indépendant du langage. Les conventions doivent être approuvées par les quatre membres : https://trello.com/c/0zXq1pHe.
