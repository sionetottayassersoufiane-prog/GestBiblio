import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import stockage
from emprunts import emprunter, retourner


class Retour(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)
        stockage.enregistrer("livres", [{"id": 8, "actif": True}])
        stockage.enregistrer("membres", [{"id": 2, "actif": True}])
        self.pret = emprunter(8, 2, "2026-12-18", "2026-12-19")

    def test_retour_et_nouveau_pret(self):
        rendu = retourner(self.pret["id"], "2026-12-18")
        self.assertEqual(rendu["retour"], "2026-12-18")
        suivant = emprunter(8, 2, "2026-12-19", "2026-12-20")
        self.assertEqual(stockage.charger("emprunts"), [rendu, suivant])

    def test_double_retour(self):
        rendu = retourner(self.pret["id"], "2026-12-21")
        with self.assertRaises(ValueError):
            retourner(self.pret["id"], "2026-12-22")
        self.assertEqual(stockage.charger("emprunts"), [rendu])

    def test_refus_sans_ecriture(self):
        for valeur in ("2026-12-17", "2026-02-30", "20261220", None):
            with self.assertRaises(ValueError):
                retourner(self.pret["id"], valeur)
        with self.assertRaises(ValueError):
            retourner(99, "2026-12-20")
        self.assertEqual(stockage.charger("emprunts"), [self.pret])
