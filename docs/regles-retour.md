# Quand un livre redevient disponible

Un prêt ouvert empêche de prêter à nouveau le même exemplaire. Après le retour, on compare le nouveau prêt avec les périodes de cet exemplaire. La date réelle de retour fait foi, même si l’échéance prévue était plus tardive.

Pour un livre prêté le 1er janvier, attendu le 10 et rendu le 4, une demande du 2 au 3 est refusée. Un prêt qui commence le 4 après le retour est accepté. Un autre exemplaire reste indépendant. Comme le programme ne stocke pas les heures, l’ordre de saisie du retour puis du prêt départage les opérations du même jour.

En cas de refus, la collection des emprunts ne doit pas changer. Les tests de chevauchement vérifient cette règle. Après intégration, contrôler aussi les titres et les noms dans les prêts ouverts pour éviter une régression du menu.
