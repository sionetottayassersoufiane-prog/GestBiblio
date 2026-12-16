package gestbiblio.storage;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.Strictness;
import java.io.IOException;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.nio.file.AtomicMoveNotSupportedException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.List;
import java.util.Objects;
import java.util.Set;

/** Écriture des listes JSON sans perte d'accents ni troncature préalable. */
public final class EcrivainJson {
    private static final Set<String> NOMS = Set.of("livres", "membres", "emprunts");
    private final Gson gson = new GsonBuilder().setPrettyPrinting()
            .serializeNulls().disableHtmlEscaping().setStrictness(Strictness.STRICT).create();
    private final Path dossier;

    public EcrivainJson(Path dossier) {
        this.dossier = Objects.requireNonNull(dossier);
    }

    public void enregistrer(String nom, List<?> lignes) throws IOException {
        if (nom == null || !NOMS.contains(nom)) {
            throw new IllegalArgumentException("Collection inconnue : " + nom);
        }
        Objects.requireNonNull(lignes, "La liste est obligatoire");
        Files.createDirectories(dossier);
        Path cible = dossier.resolve(nom + ".json");
        Path temporaire = Files.createTempFile(dossier, nom + "-", ".tmp");
        try {
            try (Writer writer = Files.newBufferedWriter(temporaire, StandardCharsets.UTF_8)) {
                gson.toJson(lignes, writer);
            }
            try {
                Files.move(temporaire, cible, StandardCopyOption.ATOMIC_MOVE,
                        StandardCopyOption.REPLACE_EXISTING);
            } catch (AtomicMoveNotSupportedException e) {
                Files.move(temporaire, cible, StandardCopyOption.REPLACE_EXISTING);
            }
        } finally {
            Files.deleteIfExists(temporaire);
        }
    }
}
