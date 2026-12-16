package gestbiblio;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.Scanner;
import java.util.concurrent.atomic.AtomicInteger;

/** Test autonome du menu, sans dépendance externe. */
public final class MenuSmokeTest {
    public static void main(String[] args) {
        AtomicInteger appels = new AtomicInteger();
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        try (Scanner scanner = new Scanner("abc\n\n9\n1\n2\n0\n");
             PrintStream sortie = new PrintStream(buffer, true, StandardCharsets.UTF_8)) {
            Main.executer(scanner, sortie, Map.of(1, appels::incrementAndGet));
        }
        String texte = buffer.toString(StandardCharsets.UTF_8);
        if (appels.get() != 1 || !texte.contains("Choix invalide")
                || !texte.contains("Module en attente")
                || !texte.contains("Au revoir !")) {
            throw new AssertionError("Échec des contrôles du menu");
        }
        System.out.println("Menu : test autonome réussi.");
    }
}
