import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import livres
import stockage


class TestLivres(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_identifiants(self):
        a = livres.ajouter("Été", "Auteur")
        b = livres.ajouter("Été", "Auteur")
        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(livres.lister(), [a, b])

    def test_champs_vides(self):
        with self.assertRaises(ValueError):
            livres.ajouter(" ", "Auteur")
        self.assertEqual(livres.lister(), [])

    def test_actifs(self):
        a = livres.ajouter("Titre", "Auteur")
        a["actif"] = False
        stockage.enregistrer("livres", [a])
        self.assertEqual(livres.lister(), [])
        self.assertGreater(livres.ajouter("Autre", "Auteur")["id"], a["id"])
