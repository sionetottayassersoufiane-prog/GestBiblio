package gestbiblio;

import java.io.PrintStream;
import java.util.Map;
import java.util.Scanner;

/** Menu commun. Chaque module fournit son action de navigation. */
public final class Main {
    private Main() {}

    public static void executer(Scanner scanner, PrintStream sortie,
                                Map<Integer, Runnable> modules) {
        while (true) {
            sortie.println("\n=== GestBiblio ===");
            sortie.println("1. Livres");
            sortie.println("2. Membres");
            sortie.println("3. Emprunts");
            sortie.println("4. Statistiques");
            sortie.println("0. Quitter");
            sortie.print("Votre choix : ");
            if (!scanner.hasNextLine()) {
                sortie.println("Fin de saisie.");
                return;
            }
            int choix;
            try {
                choix = Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                sortie.println("Choix invalide : saisissez un entier de 0 à 4.");
                continue;
            }
            if (choix == 0) {
                sortie.println("Au revoir !");
                return;
            }
            if (choix < 1 || choix > 4) {
                sortie.println("Choix invalide : saisissez un entier de 0 à 4.");
                continue;
            }
            Runnable module = modules.get(choix);
            if (module == null) {
                sortie.println("Module en attente d'intégration.");
                continue;
            }
            try {
                module.run();
            } catch (IllegalArgumentException | IllegalStateException e) {
                sortie.println("Opération refusée : " + e.getMessage());
            }
        }
    }

    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in, "UTF-8")) {
            executer(scanner, System.out, Map.of());
        }
    }
}
