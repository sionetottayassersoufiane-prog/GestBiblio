# Dossier de remise — GestBiblio (équipe 9)

**Mise à jour : 23 décembre 2026**  
**Dépôt :** https://github.com/sionetottayassersoufiane-prog/GestBiblio  
**Tableau de suivi :** https://trello.com/b/1GdPcESU/gestbiblio-2ie  
**Version publiée :** [v1.0](https://github.com/sionetottayassersoufiane-prog/GestBiblio/releases/tag/v1.0) — commit `dd6a9a2`.

## 1. Présentation

GestBiblio est une application Python en console destinée à la gestion d'une bibliothèque. Elle permet de gérer le catalogue des livres, les membres, les emprunts et les statistiques. Les données sont enregistrées localement et restent disponibles après la fermeture du programme.

## 2. Réalisations et preuves directes

Les liens ci-dessous ouvrent directement les fichiers ou les travaux concernés dans GitHub.

| Réalisation | Preuve directe |
|---|---|
| Guide d'installation et d'utilisation | [README.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/README.md) |
| Gestion des membres : inscription, modification, liste et désinscription | [membres.py](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/membres.py) |
| Tests automatisés du module Membres | [tests/test_membres.py](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/tests/test_membres.py) |
| Charte et répartition des rôles | [docs/charte.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/docs/charte.md) |
| Audit détaillé des contributions | [docs/audit-collaboration.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/docs/audit-collaboration.md) |
| Historique des modifications et validations | [Pull requests du dépôt](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pulls?q=is%3Apr) |
| Version livrée | [Publication v1.0](https://github.com/sionetottayassersoufiane-prog/GestBiblio/releases/tag/v1.0) |

## 3. Collaboration de l'équipe

L'audit actualisé après la fusion de la [PR #56](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/56) recense **47 PR fusionnées : 43 directement dans `main` et 4 dans des branches intermédiaires**. Les PR fermées sans fusion sont exclues. Répartition : Soufiane, 33 PR directes ; Nandja, 6 PR directes ; Cédric, 1 PR directe et 2 dans des branches intermédiaires ; Doriane, 3 PR directes et 2 dans des branches intermédiaires. La PR #56 ajoute une fusion directe au total de Soufiane. Les chiffres de commits hors fusion ne sont pas recalculés ici.

- **Charte d'équipe — PR #17 :** fusionnée dans `main`. Les accords des membres sont consignés dans la discussion.
- **Résolution de conflit — PR #35 :** fusionnée dans `main`, avec échanges et résolution documentés.
- **Contrôle avant remise — PR #38 :** checklist intégrée dans `main`.
- **Parcours de recette — PR #43 :** fusionnée dans `main`. La revue de Cédric et les résultats de tests sont consultables dans la PR.
- **Modification et désinscription des membres — PR #46 :** fusionnée dans `main`. La revue de Cédric et les tests du module sont consultables dans la PR.
- **Menu Membres — PR #52 :** intégrée selon l'historique des branches ; consulter la PR pour sa branche cible.
- **README et essai de Nandja — PR #54 :** guide utilisateur et compte rendu d'essai consultables dans la PR.
- **Publication v1.0 — PR #56 :** fusionnée dans `main`, avec workflow de publication, vérification de l'archive et audit actualisé.

Les détails et liens de chaque preuve sont présentés dans [preuves-collaboration.md](preuves-collaboration.md).

## 4. Essais du programme

### Essai de Nandja — compte rendu disponible

Le compte rendu publié sur la [PR #54](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/54) décrit un parcours manuel avec des données fictives : ajout d'un livre, inscription d'un membre, création d'un emprunt, fermeture puis relance de l'application, retour du livre et consultation des statistiques. Le résultat déclaré dans ce compte rendu est concluant.

### Confirmation de Cédric

La confirmation personnelle de Cédric concernant son propre essai complet du programme est distincte du compte rendu de Nandja. Elle n'est pas présentée comme déjà réalisée dans ce dossier.

## 5. Vérifications de la version publiée

Le workflow de publication de la [version v1.0](https://github.com/sionetottayassersoufiane-prog/GestBiblio/releases/tag/v1.0) annonce :
- 79 tests réussis ;
- 12 scénarios vérifiés ;
- archive publiée extraite puis testée.

Le [workflow de publication](https://github.com/sionetottayassersoufiane-prog/GestBiblio/actions/runs/51332319237) permet de consulter les résultats techniques.

## 6. État de la remise

La remise au professeur n'est pas encore effectuée.

## 7. Conclusion

Le dépôt GitHub donne accès au code source, aux fichiers de documentation, aux tests, aux propositions de modification, aux revues et à la version publiée. Les liens directs de ce dossier permettent de consulter les réalisations et les preuves associées.
