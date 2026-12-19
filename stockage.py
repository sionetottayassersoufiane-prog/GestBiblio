"""Stockage local, prévu pour un seul processus."""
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


def prochain(lignes):
    return max((x["id"] for x in lignes), default=0) + 1


def trouver(nom, numero):
    for fiche in charger(nom):
        if fiche["id"] == numero and fiche.get("actif", True):
            return fiche
    raise ValueError(f"Numéro inconnu ou inactif dans {nom}")


def enregistrer(nom, lignes):
    cible = chemin(nom)
    if not isinstance(lignes, list) or not all(isinstance(x, dict) for x in lignes):
        raise ValueError("Liste de fiches attendue")
    cible.parent.mkdir(exist_ok=True, parents=True)
    contenu = json.dumps(lignes, ensure_ascii=False, indent=2)
    with tempfile.NamedTemporaryFile(dir=cible.parent, delete=False, suffix=".tmp") as f:
        tmp = Path(f.name)
    try:
        tmp.write_text(contenu, encoding="utf-8")
        tmp.replace(cible)
    finally:
        tmp.unlink(missing_ok=True)
