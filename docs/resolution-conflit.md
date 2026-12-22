# Le stockage commun des livres et des membres

Le 19 décembre, après la fusion de la [lecture JSON](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/16), GitHub signalait que la [branche Membres](https://github.com/sionetottayassersoufiane-prog/GestBiblio/pull/9) ne pouvait plus être fusionnée directement. Les deux branches avaient ajouté stockage.py depuis une base où ce fichier était absent.

## Vérification locale

Avec les versions 40621e3 et a58bc8e et un fichier de base vide, la commande `git merge-file -p pr16/stockage.py comparaison/base pr9/stockage.py` a signalé deux zones en conflit. La première concerne la présentation du module et la seconde les fonctions ajoutées après la lecture.

Le code de lecture de la PR 16 est intégralement présent dans celui de Doriane. Pour la copie locale commune, on a donc gardé la version de Doriane avec la numérotation, la recherche de fiche et la sauvegarde. On a aussi conservé les tests de lecture de la PR 16.

Le relevé de 30 tests correspond à un essai local historique. Les propositions 9 et 16 sont depuis intégrées dans main. Le contrôle du 22 décembre sur 0eaa245 a donné 52 tests réussis. Ce relevé ne remplace pas la trace du conflit local.
