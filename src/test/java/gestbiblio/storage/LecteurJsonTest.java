package gestbiblio.storage;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class LecteurJsonTest {
    @TempDir Path dossier;
    record Livre(int id, String titre, String auteur, boolean actif) {}

    @Test void premierDemarrage() throws IOException {
        assertTrue(new LecteurJson(dossier).charger("livres", Livre.class).isEmpty());
        assertFalse(Files.exists(dossier.resolve("livres.json")));
    }

    @Test void relitUneListeSansModifierLeFichier() throws IOException {
        Path fichier = dossier.resolve("livres.json");
        String json = "[{\"id\":1,\"titre\":\"L’Étranger\",\"auteur\":\"Albert Camus\",\"actif\":true}]";
        Files.writeString(fichier, json, StandardCharsets.UTF_8);
        List<Livre> livres = new LecteurJson(dossier).charger("livres", Livre.class);
        assertEquals(List.of(new Livre(1, "L’Étranger", "Albert Camus", true)), livres);
        assertEquals(json, Files.readString(fichier, StandardCharsets.UTF_8));
    }

    @Test void refuseUnJsonCorrompuSansEcrasement() throws IOException {
        Path fichier = dossier.resolve("livres.json");
        for (String json : List.of("[", "null", "{}", "[null]", "")) {
            Files.writeString(fichier, json, StandardCharsets.UTF_8);
            assertThrows(IOException.class,
                    () -> new LecteurJson(dossier).charger("livres", Livre.class));
            assertEquals(json, Files.readString(fichier, StandardCharsets.UTF_8));
        }
    }
}
