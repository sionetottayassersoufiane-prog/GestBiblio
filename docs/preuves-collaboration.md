# Preuves de collaboration — GestBiblio (équipe 9)

**État relevé après la fusion de la PR #56 — 23 décembre 2026**

Ce document regroupe des liens directs vers les réalisations, les discussions et les validations du projet.

## 1. Chiffres de collaboration

L'audit historique actualisé après la PR #56 recense **47 PR fusionnées**, dont **43 directement dans `main`** et **4 dans des branches intermédiaires**. Les PR fermées sans fusion sont exclues. Répartition : Soufiane, 33 PR directes ; Nandja, 6 PR directes ; Cédric, 1 PR directe et 2 dans des branches intermédiaires ; Doriane, 3 PR directes et 2 dans des branches intermédiaires. Les chiffres de commits hors fusion ne sont pas recalculés dans ce résumé. Pour les règles de comptage et les limites, consulter [docs/audit-collaboration.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/docs/audit-collaboration.md).

## 2. Fichiers du projet

| Élément | Lien direct |
|---|---|
| Guide d'utilisation | [README.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/README.md) |
| Module de gestion des membres | [membres.py](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/membres.py) |
| Tests du module Membres | [tests/test_membres.py](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/tests/test_membres.py) |
| Charte de l'équipe | [docs/charte.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/docs/charte.md) |
| Audit détaillé | [docs/audit-collaboration.md](https://github.com/sionetottayassersoufiane-prog/GestBiblio/blob/main/docs/audit-collaboration.md) |
| Ensemble du dépôt | [Dépôt GestBiblio](https://github.com/sionetottayassersoufiane-prog/GestBiblio) |

## 3. Charte et organisation collective

- [PR #17 — Charte d'équipe](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/17) : proposition fusionnée dans `main`, avec les accords des membres dans la discussion.
- [Tableau Trello GestBiblio](https://trello.com/b/1GdPcESU/gestbiblio-2ie) : planification et suivi des tâches.
- [PR #38 — Contrôle avant remise](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/38) : checklist intégrée dans `main`.

## 4. Relectures et contributions

| Élément | Lien | Preuve |
|---|---|---|
| Résolution d'un conflit Git | [PR #35](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/35) | Échanges et résolution documentés ; PR fusionnée dans `main`. |
| Audit collectif | [PR #37](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/37) | Revue APPROVED de Cédric et résultats de CI consignés dans la PR. |
| Parcours de recette | [PR #43](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/43) | Fusionnée dans `main` ; revue et résultats de tests consultables. |
| Modification/désinscription des membres | [PR #46](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/46) | Fusionnée dans `main` ; revue de Cédric et tests consultables. |
| Menu Membres | [PR #52](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/52) | Travail d'intégration et revues consultables dans GitHub. |
| Guide utilisateur et essai de Nandja | [PR #54](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/54) | README et compte rendu d'essai disponibles dans la PR. |
| Publication v1.0 et audit | [PR #56](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/56) | Fusionnée dans `main` ; workflow de publication et audit actualisé. |

## 5. Essais manuels

### Nandja — compte rendu disponible

Le compte rendu de la [PR #54](https://github.com/sionetottayassoufiane-prog/GestBiblio/pull/54) décrit l'ajout d'un livre, l'inscription d'un membre, la création d'un prêt, la fermeture et la relance de l'application, le retour du livre puis la consultation des statistiques. Le résultat déclaré dans la PR est concluant.

### Cédric — confirmation personnelle distincte

La confirmation personnelle de Cédric concernant son essai complet du programme est distincte du compte rendu de Nandja. Elle n'est pas assimilée à une preuve déjà fournie par Nandja.

## 6. Publication et tests

La [version v1.0](https://github.com/sionetottayassoufiane-prog/GestBiblio/releases/tag/v1.0) est publiée à partir du commit `dd6a9a2`. Le [workflow de publication](https://github.com/sionetottayassoufiane-prog/GestBiblio/actions/runs/51332319237) annonce 79 tests réussis, 12 scénarios vérifiés et l'extraction puis le nouveau test de l'archive.
