"""Préparer une archive locale uniquement depuis un commit Git testé."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

if __name__ == "__main__":
    racine = Path(__file__).resolve().parent
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=racine)
    revision = git("rev-parse", "HEAD").decode().strip()
    fichiers = git("ls-tree", "-r", "--name-only", "-z", revision).decode().split("\0")
    noms = [n for n in fichiers if n and (n in ("README.md", "LICENSE", "data/.gitignore")
            or ("/" not in n and n.endswith(".py"))
            or (n.startswith("tests/") and n.endswith(".py"))
            or (n.startswith("docs/") and n.endswith(".md")))]
    requis = {"main.py", "livres.py", "membres.py", "emprunts.py", "stats.py",
              "stockage.py", "verifier.py", "README.md", "menu_livres.py", "menu_prets.py",
              "menu_membres.py", "menu_stats.py"}
    if requis.difference(noms):
        sys.exit("Fichiers manquants " + str(sorted(requis.difference(noms))))
    with TemporaryDirectory() as dossier:
        copie = Path(dossier)
        for nom in noms:
            fichier = copie / nom
            fichier.parent.mkdir(parents=True, exist_ok=True)
            fichier.write_bytes(git("show", revision + ":" + nom))
        subprocess.run([sys.executable, "-B", "verifier.py"], cwd=copie, check=True)
        archive = racine.parent / ("GestBiblio-candidat-" + revision[:10] + ".zip")
        with ZipFile(archive, "x", compression=8) as sortie:
            for nom in noms:
                sortie.write(copie / nom, nom)
        print(archive)
