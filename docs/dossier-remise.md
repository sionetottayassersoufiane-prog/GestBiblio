# Dossier de remise — GestBiblio (équipe 9)

**Mise à jour : 23 décembre 2026**  
**Dépôt :** https://github.com/sionetottayassersoufiane-prog/GestBiblio  
**Tableau de suivi :** https://trello.com/b/1GdPcESU/gestbiblio-2ie  
**Échéance indiquée dans le sujet :** 28 décembre 2026 à 23 h 59.

## 1. Objet

Ce document rassemble les éléments de présentation du projet, les preuves de collaboration et les vérifications techniques documentées.

## 2. État des preuves collectives

- **Charte d'équipe — PR #17 :** fusionnée dans `main`. Les quatre membres ont exprimé leur accord dans la discussion de la PR.
- **Résolution du conflit — PR #35 :** fusionnée dans `main`. La discussion et les éléments de résolution doivent être conservés comme preuve du travail collaboratif.
- **Contrôle avant remise — PR #38 :** fusionnée dans `main`. La checklist est intégrée, mais elle ne prouve pas à elle seule que la remise au professeur a eu lieu.
- **Audit des contributions — PR #37 :** revue APPROVED par Cédric sur le commit `9274854`, avec CI annoncée à 60 tests réussis. L'audit distingue 37 PR fusionnées vers `main` et 4 vers des branches intermédiaires, soit 41 au total dans son relevé. Les décomptes individuels de commits et de revues doivent rester rattachés à la méthode et à la date de cet audit.
- **Modification et désinscription des membres — PR #46 :** Cédric a publié une nouvelle revue APPROVED le 23 décembre après correction du chemin des tests. La revue confirme que les tests sont découverts dans `tests/test_membres.py` et que le workflow associé a réussi avec 67 tests. La revue technique et ses résultats sont accessibles dans la discussion GitHub.
- **Menu Membres — PR #52 :** intégrée dans la branche `feature/retrait-membres` selon l'audit ; elle dépend de la PR #46. La PR et sa branche de travail sont accessibles dans GitHub.
- **README — PR #54 :** intégrée dans la branche de parcours/recette selon l'audit. Le compte rendu d'essai de Nandja y est conservé. Le guide utilisateur est documenté dans cette proposition.
- **Parcours de recette — PR #43 :** Cédric a commenté les résultats de CI (72 tests sur un commit précédent), puis a approuvé le commit `e7ab0d3` après examen de 12 fichiers et 79 tests réussis. La revue et les résultats des tests sont consultables dans GitHub.
- **Intégration des menus — PR #55 :** proposition de Soufiane ; la proposition est consultable dans GitHub.

Les liens et détails sont regroupés dans [preuves-collaboration.md](preuves-collaboration.md) et dans l'[audit de collaboration](audit-collaboration.md).

## 3. Essais du programme

### Essai de Nandja — réalisé

Le compte rendu publié sur la PR #54 décrit un parcours manuel avec données fictives : ajout d'un livre, inscription d'un membre, création d'un emprunt, fermeture puis relance de l'application, retour du livre et consultation des statistiques. Le résultat déclaré est concluant.

## 4. Vérifications techniques disponibles

Une copie locale extraite du dossier de travail a produit les résultats suivants :

| Vérification | Résultat | Portée |
|---|---|---|
| `python verifier.py` | 76 tests réussis | Copie locale extraite du ZIP |
| `python recette25.py` | 12 scénarios vérifiés sur données fictives | Copie locale extraite du ZIP |
| `python main.py` avec le choix `0` | Menu affiché puis sortie normale | Vérification de démarrage uniquement |

Ces résultats ne prouvent pas que le même état est déjà présent sur le commit actuel de `main`. Pour la remise définitive, refaire les commandes sur un clone propre de la version retenue et conserver le SHA ainsi que les sorties.

