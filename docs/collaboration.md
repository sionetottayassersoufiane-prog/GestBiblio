# Suivre le travail à quatre

Avant une tâche, on met main à jour avec `git switch main` puis `git pull --ff-only`. On prend une carte, on crée une branche et on ouvre une PR. Chaque personne garde au maximum deux tâches en cours. On utilise les préfixes feat, fix, docs ou test suivis de deux points et d’une description précise.

Le lien de la carte figure dans la PR et la PR est jointe à la carte. On passe en revue à l’ouverture de la PR prête à relire. On protège main et on attend une approbation indépendante et les contrôles applicables avant la fusion. Une PR fermée sans fusion ne suffit pas.

À chaque jalon, les rôles tournent selon la charte. Chacun vérifie ses 10 commits utiles, ses 3 PR fusionnées et ses 3 revues commentées au minimum. Chaque module doit contenir une contribution d’un autre membre. On teste également un module différent du sien.

On note les décisions sur Trello et on explique dans une PR un conflit réellement résolu avec les deux intentions, le choix et le test effectué. Le bilan s’appuie sur les liens vérifiables du dépôt.
