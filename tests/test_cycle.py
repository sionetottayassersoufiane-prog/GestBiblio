from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import livres
import stockage
from emprunts import emprunter, retourner


class Cycle(TestCase):
    def test_exemplaires_et_historique(self):
        with TemporaryDirectory() as d, patch.object(stockage, "DOSSIER", Path(d)):
            stockage.enregistrer("membres", [{"id": 1, "actif": True}])
            a, b = [livres.ajouter("Été", "Awa") for _ in range(2)]
            dates = ("2026-12-19", "2026-12-22")
            p = emprunter(a["id"], 1, *dates)
            second = emprunter(b["id"], 1, *dates)
            with self.assertRaises(ValueError):
                livres.supprimer(a["id"])
            with self.assertRaises(ValueError):
                emprunter(a["id"], 1, *dates)
            rendu = retourner(p["id"], "2026-12-21")
            livres.supprimer(a["id"])
            self.assertEqual(livres.lister(), [b])
            self.assertEqual(stockage.charger("emprunts"), [rendu, second])
            with self.assertRaises(ValueError):
                emprunter(a["id"], 1, *dates)
