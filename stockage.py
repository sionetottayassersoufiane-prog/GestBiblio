from pathlib import Path
import json
import os
import tempfile

DOSSIER = Path(os.environ.get("GESTBIBLIO_DATA", Path(__file__).parent / "data"))


def chemin(nom):
    if nom not in ("livres", "membres", "emprunts"):
        raise ValueError("Collection inconnue")
    return DOSSIER / (nom + ".json")


def charger(nom):
    fichier = chemin(nom)
    try:
        lignes = json.loads(fichier.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except (ValueError, UnicodeError) as erreur:
        raise ValueError(f"Fichier illisible : {fichier}. Vérifier la sauvegarde.") from erreur
    if not isinstance(lignes, list) or not all(isinstance(x, dict) for x in lignes):
        raise ValueError(f"Liste de fiches attendue dans {fichier}")
    return lignes
