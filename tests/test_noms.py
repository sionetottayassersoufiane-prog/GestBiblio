from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import membres


class Noms(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_identite_et_historique(self):
        a = membres.inscrire("  Aïcha  ")
        b = membres.inscrire("Aïcha")
        for nom in ("", "   ", "\t"):
            with self.assertRaises(ValueError):
                membres.modifier(a["id"], nom)
        self.assertEqual(membres.lister(), [a, b])
        pret = {"membre_id": b["id"], "retour": None}
        stockage.enregistrer("emprunts", [pret])
        with self.assertRaises(ValueError):
            membres.desinscrire(b["id"])
        self.assertEqual(membres.lister(), [a, b])
        pret["retour"] = "2026-12-21"
        stockage.enregistrer("emprunts", [pret])
        membres.desinscrire(b["id"])
        self.assertEqual(membres.lister(), [a])
        self.assertEqual(stockage.charger("emprunts"), [pret])
        self.assertGreater(membres.inscrire("Aïcha")["id"], b["id"])
