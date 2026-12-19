# Ce que fait le bibliothécaire

~~~mermaid
flowchart LR
 B[Bibliothécaire] --> L[Livres]
 B --> M[Membres]
 B --> P[Emprunts]
 B --> S[Statistiques]
 L --> A[Ajouter, modifier ou retirer un exemplaire]
 L --> F[Rechercher un titre ou un auteur]
 M --> I[Inscrire un lecteur]
 M --> D[Modifier sa fiche ou le désinscrire]
 P --> E[Enregistrer un prêt]
 P --> R[Enregistrer un retour]
 P --> T[Voir les prêts ouverts et les retards]
 S --> C[Afficher les classements et le taux]
~~~

Pour un nouveau lecteur, le bibliothécaire crée une fiche et cherche un exemplaire disponible. Il saisit les deux numéros et les dates. Si le livre est déjà pris, la demande est refusée. Au retour, il retrouve le numéro du prêt, le clôture puis vérifie la disponibilité du livre.
