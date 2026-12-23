# Parcours d'un emprunt

Le menu transmet les deux numéros et les dates. Le module des emprunts utilise directement le stockage pour retrouver les fiches actives.

```mermaid
sequenceDiagram
    actor U as Utilisateur
    participant M as Menu
    participant E as Emprunts
    participant S as Stockage
    U->>M: Livre, membre, début, échéance
    M->>E: emprunter(livre_id, membre_id, debut, echeance)
    E->>S: trouver(livres, livre_id)
    S-->>E: Livre actif ou erreur
    E->>S: trouver(membres, membre_id)
    S-->>E: Membre actif ou erreur
    E->>E: Vérifier le format et l’ordre des dates
    E->>S: charger(emprunts)
    E->>E: Refuser un prêt ouvert ou une période déjà occupée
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

## En cas de refus

La première erreur interrompt la séquence. Une fiche absente ou inactive arrête le traitement avant la lecture des prêts. Une échéance antérieure au début est refusée. Un prêt encore ouvert bloque un nouveau prêt du même exemplaire. Dans ces cas, aucune donnée n’est enregistrée.

Si tout est valide, le programme attribue un numéro stable et laisse le retour à null. La confirmation arrive après la sauvegarde.

Depuis la PR 48, on compare aussi les périodes des prêts rendus du même exemplaire. Pour un livre rendu le 4, un prêt du 2 au 3 est refusé si le livre était pris depuis le 1er. Un nouveau prêt peut commencer le 4 après le retour.

## Scénarios à tester

| Cas | Résultat attendu |
|---|---|
| Période déjà occupée | Refus sans écriture |
| Début le jour du retour confirmé | Nouveau numéro, ancien prêt conservé |
| Prêt valide | Une fiche ajoutée |
| Livre déjà emprunté | Refus, fichier inchangé |
| Livre ou membre inconnu | Le menu indique le numéro inconnu ou inactif et la collection concernée. Aucun fichier ne change. |
| Membre inactif | Refus, fichier inchangé |
| Livre inactif | Refus, fichier inchangé |
| Échéance antérieure | Refus, fichier inchangé |

Le test test_refus_sans_modification dans tests/test_disponibilite.py compare le contenu des fichiers avant et après chaque refus. Les deux cas avec le numéro 99 couvrent séparément le livre inconnu et le membre inconnu. Ce test passe sur main au commit 0eaa245. Les tests de tests/test_chevauchement.py vérifient aussi le refus sans écriture et la réutilisation le jour du retour.
