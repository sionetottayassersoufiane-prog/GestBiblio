# Le stockage commun des livres et des membres

Le 19 décembre, après la fusion de la [lecture JSON](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/16), GitHub signalait que la [branche Membres](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/9) ne pouvait plus être fusionnée directement. Les deux branches avaient ajouté stockage.py depuis une base où ce fichier était absent.

## Vérification locale

Avec les versions 40621e3 et a58bc8e et un fichier de base vide, la commande `git merge-file -p pr16/stockage.py comparaison/base pr9/stockage.py` a signalé deux zones en conflit. La première concerne la présentation du module et la seconde les fonctions ajoutées après la lecture.

Le code de lecture de la PR 16 est intégralement présent dans celui de Doriane. Pour la copie locale commune, on a donc gardé la version de Doriane avec la numérotation, la recherche de fiche et la sauvegarde. On a aussi conservé les tests de lecture de la PR 16.

Le relevé de 30 tests correspond à un essai local historique. Les PR 9 et 16 sont depuis intégrées dans main. Un contrôle du 22 décembre sur le commit `0eaa24563f4d40a40ab615c8cfdad0bc8fb68042` (fusion de la PR 53) a donné 52 tests réussis. Ce relevé est distinct du contrôle de la branche de recette décrit ci-dessous.

## Conflit de la branche de recette du 22 décembre

La [PR 43](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/43) était en conflit avec main. Le [commit de résolution](https://github.com/sionetottayassersoufiane-prog/GestBiblio/commit/0ea9a270b4f3416c230e9a30baa93bf61fd15718) réunit le travail de la branche de recette 429dfba et main 5a25bd0. Les deux historiques sont conservés.

Dans emprunts.py, on garde le contrôle des chevauchements et les détails des prêts de main. Dans membres.py, la version de répétition conserve la modification et la désinscription nécessaires au menu. Le classement conserve les tests du retrait, en plus de la correction de la PR 41. Les documents de recette, les tests de redémarrage et les menus restent disponibles sur la branche commune. La version de répétition sert aux contrôles pendant que les propositions individuelles attendent leur intégration.

Sur la copie extraite du commit `0ea9a270b4f3416c230e9a30baa93bf61fd15718`, les commandes `python verifier.py` et `python recette25.py` ont exécuté respectivement 68 tests et 12 scénarios avec succès. Il s'agit d'un commit différent de `0eaa24563f4d40a40ab615c8cfdad0bc8fb68042`, qui correspond au contrôle de 52 tests mentionné plus haut. On a également relancé le programme après un prêt et vérifié que l’occupation passe de 100 % à 0 % après le retour. Les [contrôles GitHub](https://github.com/sionetottayassersoufiane-prog/GestBiblio/actions/runs/51116346619) ont réussi sur cette branche. Ces résultats concernent la répétition.
