package gestbiblio.storage;

import com.google.gson.JsonParser;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import static org.junit.jupiter.api.Assertions.*;

class EcrivainJsonTest {
    @TempDir Path dossier;

    @Test void conserveLesAccentsEtLesValeursNulles() throws Exception {
        EcrivainJson ecrivain = new EcrivainJson(dossier);
        String titre = "L’Étranger — Édition spéciale";
        ecrivain.enregistrer("livres", List.of(Map.of("id", 1, "titre", titre)));
        String json = Files.readString(dossier.resolve("livres.json"), StandardCharsets.UTF_8);
        assertTrue(json.contains(titre));
        assertEquals(titre, JsonParser.parseString(json).getAsJsonArray()
                .get(0).getAsJsonObject().get("titre").getAsString());
        Map<String, Object> pret = new LinkedHashMap<>();
        pret.put("id", 1);
        pret.put("retour", null);
        ecrivain.enregistrer("emprunts", List.of(pret));
        assertTrue(JsonParser.parseString(Files.readString(dossier.resolve("emprunts.json")))
                .getAsJsonArray().get(0).getAsJsonObject().get("retour").isJsonNull());
    }

    @Test void remplaceLaListeEtRefuseLesNomsInconnus() throws Exception {
        EcrivainJson ecrivain = new EcrivainJson(dossier);
        ecrivain.enregistrer("livres", List.of(Map.of("id", 1)));
        ecrivain.enregistrer("livres", List.of());
        assertEquals(0, JsonParser.parseString(Files.readString(dossier.resolve("livres.json")))
                .getAsJsonArray().size());
        assertThrows(IllegalArgumentException.class,
                () -> ecrivain.enregistrer("../intrus", List.of()));
    }
}
