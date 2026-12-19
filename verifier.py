"""Lancer la suite dans un dossier de données isolé."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


if __name__ == "__main__":
    racine = Path(__file__).resolve().parent
    if not any((racine / "tests").glob("test_*.py")):
        sys.exit("Aucun fichier de test trouvé.")
    with TemporaryDirectory() as dossier:
        resultat = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
            cwd=racine, env=dict(os.environ, GESTBIBLIO_DATA=dossier))
        sys.exit(resultat.returncode)
