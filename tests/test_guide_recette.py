"""Contrôler la recette et les références locales du guide utilisateur."""
from pathlib import Path
import re
import subprocess
import sys
import unittest

RACINE = Path(__file__).resolve().parents[1]


class GuideEtRecette(unittest.TestCase):
    def test_recette_sur_donnees_fictives(self):
        resultat = subprocess.run(
            [sys.executable, "-B", "recette25.py"],
            cwd=RACINE, capture_output=True, text=True, encoding="utf-8",
            timeout=30
        )
        self.assertEqual(resultat.returncode, 0, resultat.stdout + resultat.stderr)
        self.assertIn("12 scénarios vérifiés", resultat.stdout)

    def test_liens_locaux_du_readme(self):
        guide = (RACINE / "README.md").read_text(encoding="utf-8")
        for cible in re.findall(r"\]\((docs/[^)]+)\)", guide):
            with self.subTest(cible=cible):
                self.assertTrue((RACINE / cible).is_file(), cible)
        for fichier in ("main.py", "verifier.py", "recette25.py"):
            with self.subTest(fichier=fichier):
                self.assertTrue((RACINE / fichier).is_file(), fichier)
