package gestbiblio.storage;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonParseException;
import com.google.gson.Strictness;
import com.google.gson.reflect.TypeToken;
import java.io.IOException;
import java.io.Reader;
import java.lang.reflect.Type;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.Set;

/** Charge une liste JSON ; seul un fichier absent équivaut à une liste vide. */
public final class LecteurJson {
    private static final Set<String> NOMS = Set.of("livres", "membres", "emprunts");
    private final Gson gson = new GsonBuilder().setStrictness(Strictness.STRICT).create();
    private final Path dossier;

    public LecteurJson(Path dossier) {
        this.dossier = Objects.requireNonNull(dossier);
    }

    public <T> List<T> charger(String nom, Class<T> classe) throws IOException {
        if (nom == null || !NOMS.contains(nom)) {
            throw new IllegalArgumentException("Collection inconnue : " + nom);
        }
        Objects.requireNonNull(classe, "Le type des éléments est obligatoire");
        Path fichier = dossier.resolve(nom + ".json");
        Type type = TypeToken.getParameterized(List.class, classe).getType();
        try (Reader reader = Files.newBufferedReader(fichier, StandardCharsets.UTF_8)) {
            List<T> lignes = gson.fromJson(reader, type);
            if (lignes == null || lignes.stream().anyMatch(Objects::isNull)) {
                throw new IOException("Liste JSON invalide : " + fichier);
            }
            return new ArrayList<>(lignes);
        } catch (NoSuchFileException e) {
            return new ArrayList<>();
        } catch (JsonParseException e) {
            throw new IOException("JSON invalide : " + fichier, e);
        }
    }
}
