# Diagramme de cas d'utilisation – GestBiblio

Le bibliothécaire utilise les quatre modules de GestBiblio pour gérer les livres, les membres, les prêts et les statistiques.

~~~mermaid
flowchart LR
 B[Bibliothécaire] --> L[Livres]
 B --> M[Membres]
 B --> P[Emprunts]
 B --> S[Statistiques]
 L --> A[Ajouter, modifier ou retirer un exemplaire]
 L --> F[Rechercher un titre ou un auteur]
 M --> I[Inscrire un lecteur ou consulter la liste]
 M --> D[Modifier sa fiche ou le désinscrire]
 P --> E[Enregistrer un prêt]
 P --> R[Enregistrer un retour]
 P --> T[Voir les prêts ouverts et les retards]
 S --> C[Voir les livres et les membres les plus actifs et le taux d’occupation]
~~~

## Gestion des livres
- Ajouter un livre
- Modifier un livre
- Retirer un livre du catalogue sans effacer les anciens prêts
- Consulter et rechercher les livres

## Gestion des membres
- Inscrire un membre
- Modifier un membre
- Désinscrire un membre
- Consulter la liste des membres

## Gestion des emprunts
- Enregistrer un emprunt
- Enregistrer un retour
- Consulter les emprunts en cours
- Consulter les emprunts en retard

## Statistiques
- Consulter les livres les plus empruntés
- Consulter les membres les plus actifs
- Consulter le taux d'occupation

## Exemple de prêt et de retour

Pour un nouveau lecteur, le bibliothécaire crée une fiche et cherche un exemplaire disponible. Il saisit les deux numéros et les dates. Si le livre est déjà pris, la demande est refusée. Au retour, il retrouve le numéro du prêt, le clôture puis vérifie la disponibilité du livre.
