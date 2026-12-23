import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import stockage
from emprunts import emprunter


class TestEmprunts(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(d.name))
        p.start()
        self.addCleanup(p.stop)
        stockage.enregistrer("livres", [{"id": 1, "actif": True}])
        stockage.enregistrer("membres", [{"id": 1, "actif": True}])

    def test_valide(self):
        fiche = emprunter(1, 1, "2026-12-18", "2026-12-19")
        self.assertIsNone(fiche["retour"])
        self.assertEqual(stockage.charger("emprunts"), [fiche])

    def test_dates(self):
        with self.assertRaises(ValueError):
            emprunter(1, 1, "2026-12-19", "2026-12-18")
        self.assertEqual(stockage.charger("emprunts"), [])

    def test_double(self):
        fiche = emprunter(1, 1, "2026-12-18", "2026-12-19")
        with self.assertRaises(ValueError):
            emprunter(1, 1, "2026-12-18", "2026-12-19")
        self.assertEqual(stockage.charger("emprunts"), [fiche])

    def test_inactif(self):
        stockage.enregistrer("membres", [{"id": 1, "actif": False}])
        with self.assertRaises(ValueError):
            emprunter(1, 1, "2026-12-18", "2026-12-19")
        self.assertEqual(stockage.charger("emprunts"), [])
