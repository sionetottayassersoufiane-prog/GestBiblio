# Parcours d'un emprunt

Proposition de conception à relire par l'équipe.

```mermaid
sequenceDiagram
    actor U as Utilisateur
    participant M as Menu
    participant E as Emprunts
    participant L as Catalogue
    participant A as Membres
    participant S as Stockage
    U->>M: Livre, membre, début, échéance
    M->>E: emprunter(livre_id, membre_id, debut, echeance)
    E->>L: Vérifier livre actif
    L->>S: charger(livres)
    E->>A: Vérifier membre actif
    A->>S: charger(membres)
    E->>S: charger(emprunts)
    E->>E: Vérifier dates et absence de prêt ouvert
    alt Conditions satisfaites
        E->>S: enregistrer(emprunts, liste mise à jour)
        S-->>E: Écriture réussie
        E-->>M: Fiche avec retour null
        M-->>U: Confirmation
    else Condition invalide
        E-->>M: ValueError
        M-->>U: Motif du refus
    end
```

## Invariants

- Identifiants stables et dates ISO 8601.
- Échéance supérieure ou égale au début.
- Livre et membre actifs.
- Aucun autre prêt ouvert pour ce livre.
- Aucun appel à enregistrer en cas de validation refusée.
- Retour initial null. Confirmation seulement après écriture réussie.

## Scénarios à tester

| Cas | Résultat attendu |
|---|---|
| Prêt valide | Une fiche ajoutée |
| Livre déjà emprunté | Refus, fichier inchangé |
| Livre ou membre inconnu | Le menu indique le numéro inconnu ou inactif et la collection concernée. Aucun fichier ne change. |
| Membre inactif | Refus, fichier inchangé |
| Livre inactif | Refus, fichier inchangé |
| Échéance antérieure | Refus, fichier inchangé |

Ce document décrit le comportement attendu, pas une preuve de tests exécutés.
