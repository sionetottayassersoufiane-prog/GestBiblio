# Dossier de remise — GestBiblio (équipe 9)

**Mise à jour : 23 décembre 2026**  
**Dépôt :** https://github.com/sionetottayassersoufiane-prog/GestBiblio  
**Tableau de suivi :** https://trello.com/b/1GdPcESU/gestbiblio-2ie  
**Échéance indiquée dans le sujet :** 28 décembre 2026 à 23 h 59.

## 1. Objet

Ce document rassemble les éléments disponibles pour préparer la remise du projet. Il distingue les modifications fusionnées dans `main`, celles intégrées seulement dans une branche de travail, les essais réalisés et les vérifications encore attendues. Une approbation de revue ou une fusion dans une branche intermédiaire ne signifie pas que le travail est livré dans `main`.

## 2. État des preuves collectives

- **Charte d'équipe — PR #17 :** fusionnée dans `main`. Les quatre membres ont exprimé leur accord dans la discussion de la PR.
- **Résolution du conflit — PR #35 :** fusionnée dans `main`. La discussion et les éléments de résolution doivent être conservés comme preuve du travail collaboratif.
- **Contrôle avant remise — PR #38 :** fusionnée dans `main`. La checklist est intégrée, mais elle ne prouve pas à elle seule que la remise au professeur a eu lieu.
- **Audit des contributions — PR #37 :** revue APPROVED par Cédric sur le commit `9274854`, avec CI annoncée à 60 tests réussis. L'audit distingue 37 PR fusionnées vers `main` et 4 vers des branches intermédiaires, soit 41 au total dans son relevé. Les décomptes individuels de commits et de revues doivent rester rattachés à la méthode et à la date de cet audit.
- **Modification et désinscription des membres — PR #46 :** Cédric a publié une nouvelle revue APPROVED le 23 décembre après correction du chemin des tests. La revue confirme que les tests sont découverts dans `tests/test_membres.py` et que le workflow associé a réussi avec 67 tests. Ne pas confondre cette approbation avec une fusion dans `main`.
- **Menu Membres — PR #52 :** intégrée dans la branche `feature/retrait-membres` selon l'audit ; elle dépend de la PR #46. Cette intégration intermédiaire n'est pas une livraison dans `main`.
- **README — PR #54 :** intégrée dans la branche de parcours/recette selon l'audit. Le compte rendu d'essai de Nandja y est conservé. **Aucune nouvelle relecture du README par Cédric n'est demandée.**
- **Parcours de recette — PR #43 :** Cédric a commenté les résultats de CI (72 tests sur un commit précédent), puis a approuvé le commit `e7ab0d3` après examen de 12 fichiers et 79 tests réussis. Cette approbation ne prouve pas à elle seule que la branche est fusionnée dans `main`.
- **Intégration des menus — PR #55 :** proposition de Soufiane ; elle était encore en brouillon et signalée avec des conflits dans le dernier état relevé. Ne pas la présenter comme fusionnée.

Les liens et détails sont regroupés dans [preuves-collaboration.md](preuves-collaboration.md) et dans l'[audit de collaboration](audit-collaboration.md).

## 3. Essais du programme

### Essai de Nandja — réalisé

Le compte rendu publié sur la PR #54 décrit un parcours manuel avec données fictives : ajout d'un livre, inscription d'un membre, création d'un emprunt, fermeture puis relance de l'application, retour du livre et consultation des statistiques. Le résultat déclaré est concluant.

### Essai de Cédric — à compléter

Cédric a déjà vérifié manuellement les menus Livres et Membres sur la branche de parcours, mais cet essai partiel ne remplace pas l'essai complet demandé pour la remise. Il reste à consigner un parcours complet du programme, avec la date, la branche ou le commit essayé, les étapes réalisées et le résultat observé.

**Important :** Cédric n'a plus besoin de relire le README. Son essai pratique du programme reste attendu.

## 4. Vérifications techniques disponibles

Une copie locale extraite du dossier de travail a produit les résultats suivants :

| Vérification | Résultat | Portée |
|---|---|---|
| `python verifier.py` | 76 tests réussis | Copie locale extraite du ZIP |
| `python recette25.py` | 12 scénarios vérifiés sur données fictives | Copie locale extraite du ZIP |
| `python main.py` avec le choix `0` | Menu affiché puis sortie normale | Vérification de démarrage uniquement |

Ces résultats ne prouvent pas que le même état est déjà présent sur le commit actuel de `main`. Pour la remise définitive, refaire les commandes sur un clone propre de la version retenue et conserver le SHA ainsi que les sorties.

## 5. Points restant à terminer avant la remise

- [ ] Consigner l'essai complet du programme réalisé par Cédric.
- [ ] Vérifier que les changements nécessaires des PR #46 et #52 sont intégrés dans la branche de livraison prévue, puis dans `main) selon l'ordre décidé par l'équipe.
- [ ] Vérifier la destination finale du README et de la branche de recette ; ne pas assimiler une fusion dans une branche intermédiaire à une fusion dans `main`.
- [ ] Résoudre les conflits de la PR #55 et refaire les contrôles avant toute intégration.
- [ ] Refaire les tests sur un clone propre du commit final et enregistrer le SHA.
- [ ] Vérifier les droits d'accès du professeur au dépôt et au tableau Trello.
- [ ] Publier la version finale après validation de l'équipe et conserver le lien de la version publiée.
- [ ] Confirmer la remise au professeur et conserver le reçu ou toute preuve de dépôt.

## 6. État de remise

- Version finale publiée : **à confirmer**
- SHA final testé : **à confirmer**
- Essai complet de Cédric : **à effectuer / consigner**
- Date effective de remise : **à confirmer**
- Reçu de remise : **non disponible dans les éléments vérifiés**

## 7. Limites

L'état des cartes Trello n'a pas été modifié par cette mise à jour. Les statuts doivent être comparés au tableau réel. Les essais et approbations sont rapportés comme ils apparaissent dans les PR ; aucune réunion, signature, fusion ou remise n'est inventée.

---
Document de préparation collective. Il ne constitue pas, à lui seul, une preuve de remise au professeur.
