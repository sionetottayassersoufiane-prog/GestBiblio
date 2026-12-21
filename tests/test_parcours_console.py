from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest


class ParcoursConsole(unittest.TestCase):
    def test_reprise_apres_fermeture(self):
        with tempfile.TemporaryDirectory() as dossier:
            def session(*choix):
                resultat = subprocess.run(
                    [sys.executable, "-B", "-X", "utf8", "main.py"],
                    cwd=Path(__file__).resolve().parents[1],
                    env=dict(os.environ, GESTBIBLIO_DATA=dossier),
                    input="\n".join(choix) + "\n", encoding="utf-8",
                    capture_output=True, timeout=15)
                self.assertEqual(resultat.returncode, 0, resultat.stderr)
                return resultat.stdout

            session("2", "2", "Awa", "2", "Awa", "3", "2", "Aya", "0",
                    "1", "3", "Été", "Ali", "3", "Hiver", "Ali", "0",
                    "3", "3", "1", "2", "2026-12-18", "2026-12-19", "0", "0")
            lecture = session("2", "1", "0", "3", "1", "0", "4", "0", "0")
            for attendu in ("1 Awa", "2 Aya", "Prêt 1", "Membre 2", "50 %"):
                self.assertIn(attendu, lecture)
            retour = session("3", "4", "1", "2026-12-19", "0", "4", "0", "0")
            self.assertIn("Retour enregistré", retour)
            self.assertIn(" : 0 %", retour)
            self.assertIn("Été", retour)
