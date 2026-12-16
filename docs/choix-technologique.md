# Choix technologique — proposition Java

Carte Trello : https://trello.com/c/DC6vS8Us

Le chef de projet souhaite retenir Java. Le sujet officiel et le README initial mentionnent Python. L'adoption de Java est donc **conditionnée à l'accord de l'enseignant et des quatre membres**. Cette proposition ne modifie pas encore le README de main.

## Socle proposé

- Java 17 (version minimale), Maven 3.9 ou compatible.
- Gson pour sérialiser les trois listes JSON UTF-8.
- JUnit Jupiter pour les tests automatisés.
- Application console, sans base de données externe.

## Structure cible

```text
src/main/java/gestbiblio/
    Main.java
    model/
    service/
    storage/
src/test/java/gestbiblio/
data/
docs/
pom.xml
```

Les quatre modules demeurent Livres, Membres, Emprunts et Statistiques. Le stockage et le menu sont communs. Les contrats et champs JSON proposés figurent sur https://trello.com/c/0zXq1pHe.

## Vérifications proposées

Une fois le projet Maven intégré : `mvn test` lance les tests des quatre modules ; `mvn package` compile le projet. Les commandes définitives seront vérifiées sur un clone propre avant publication du README.

## Décision

- Accord de l'enseignant : à confirmer.
- Accords des quatre membres : à recueillir dans la carte Conventions.
- Si Java est refusé, conserver Python conformément au sujet.
