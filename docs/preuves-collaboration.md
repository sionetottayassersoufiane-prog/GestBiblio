# Preuves de collaboration — GestBiblio (équipe 9)

**État relevé le 23 décembre 2026**

Ce document regroupe les liens GitHub utiles et précise ce que chaque élément démontre. Une PR ouverte, une approbation ou une fusion dans une branche intermédiaire ne doit pas être présentée comme une fusion dans `main`.

## 1. Charte et organisation collective

- [PR #17 — Charte d'équipe](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/17) : fusionnée dans `main`. Les quatre membres ont exprimé leur accord dans la discussion.
- [Tableau Trello GestBiblio](https://trello.com/b/1GdPcESU/gestbiblio-2ie) : support de planification et de suivi. Vérifier les cartes et leurs états directement sur le tableau avant la remise.
- [PR #38 — Contrôle avant remise](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/38) : checklist fusionnée dans `main`. Elle documente les contrôles à effectuer, pas la remise effective.

## 2. Relectures et décisions vérifiables

| Élément | Preuve | Ce que cela établit |
|---|---|---|
| Résolution d'un conflit Git | [PR #35](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/35) | Discussion et résolution documentées ; PR fusionnée dans `main`. |
| Audit collectif | [PR #37](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/37) | Cédric a publié une revue APPROVED sur le commit `9274854`. La CI indiquée dans la revue compte 60 tests réussis. |
| Modification/désinscription des membres | [PR #46](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/46) | Cédric a approuvé après correction du placement des tests. La revue du 23 décembre indique 67 tests réussis dans le workflow associé au commit `706a85c`. |
| Menu Membres | [PR #52](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/52) | Revues de Soufiane ; intégration intermédiaire dans `feature/retrait-membres` selon l'audit. Dépend de #46. |
| Guide utilisateur | [PR #54](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/54) | README et compte rendu d'essai de Nandja. Intégration dans la branche de parcours/recette, pas à présenter comme livraison dans `main`. La relecture du README par Cédric n'est plus demandée. |
| Parcours de recette | [PR #43](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/43) | Cédric a approuvé le commit `e7ab0d3` après examen de 12 fichiers ; sa revue mentionne 79 tests réussis. Cette approbation n'est pas une preuve de fusion dans `main`. |
| Menu principal et Livres | [PR #55](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/55) | Proposition de Soufiane ; à vérifier après résolution des conflits. Ne pas la déclarer intégrée tant que GitHub ne confirme pas la fusion. |

## 3. Essais humains

### Nandja — essai complet déclaré réalisé

Le compte rendu sur la PR #54 décrit : ajout d'un livre, inscription d'Awa, création d'un prêt, fermeture et relance de l'application, retour du livre, puis consultation des statistiques. Le résultat déclaré dans la PR est concluant.

### Cédric — essai complet encore attendu

Une revue de Cédric sur la PR #43 décrit des vérifications manuelles des menus Livres et Membres. C'est une preuve de test partiel. Pour satisfaire l'essai complet demandé, il reste à consigner le parcours de bout en bout, la date, le commit testé, les étapes et les éventuelles difficultés.

**À ne pas confondre :** Cédric n'a plus besoin de relire le README de la PR #54. En revanche, son essai pratique complet du programme reste attendu.

## 4. Décompte des contributions

L'[audit de collaboration](audit-collaboration.md) contient plusieurs relevés historiques. Son actualisation la plus récente mentionne 41 PR fusionnées au total dans son périmètre, dont 37 vers `main` et 4 vers des branches intermédiaires. Les chiffres plus anciens de commits et de revues ne doivent pas être repris comme un décompte final sans préciser leur date, leur méthode et les identifiants contrôlés.

Pour la remise, vérifier séparément pour chaque membre :
- les commits personnels utiles, hors commits de fusion et commits d'assistance ;
- les PR réellement fusionnées dans `main` ;
- les PR fusionnées seulement dans une branche intermédiaire ;
- les revues écrites/commentaires sur les PR d'autres auteurs ;
- les contributions croisées et les essais d'un module qui n'est pas le sien.

Ne pas attribuer à une personne une contribution simplement parce que son compte apparaît dans une discussion ou qu'une IA a aidé à préparer une revue.

## 5. Preuves à ajouter après les derniers contrôles

- [ ] Compte rendu de l'essai complet de Cédric.
- [ ] SHA de la version finale testée et sorties complètes des tests.
- [ ] Lien de la version publiée et date de publication.
- [ ] Confirmation de l'accès du professeur.
- [ ] Reçu ou preuve de remise au professeur.
- [ ] Vérification finale des cartes Trello et des contributions croisées.

---
Document de synthèse des preuves GitHub ; les liens d'origine restent les sources à consulter.
