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

    def test_modifier(self):
        a = livres.ajouter("Ancien", "Auteur")
        b = livres.modifier(a["id"], "Nouveau", "Auteur")
        self.assertEqual(b["id"], a["id"])
        self.assertEqual(livres.lister()[0]["titre"], "Nouveau")

    def test_retrait(self):
        a = livres.ajouter("Titre", "Auteur")
        livres.supprimer(a["id"])
        self.assertEqual(livres.lister(), [])
        self.assertFalse(stockage.charger("livres")[0]["actif"])

    def test_retrait_emprunte(self):
        a = livres.ajouter("Titre", "Auteur")
        stockage.enregistrer("emprunts", [{"livre_id": a["id"], "retour": None}])
        with self.assertRaises(ValueError):
            livres.supprimer(a["id"])
        self.assertEqual(livres.lister(), [a])

    def test_recherche_sans_accents(self):
        a = livres.ajouter("Économie générale", "KABORE")
        self.assertEqual(livres.rechercher("economie generale"), [a])
        self.assertEqual(livres.rechercher("kaboré"), [a])
        self.assertEqual(livres.rechercher("ÉCONOMIE"), [a])
        self.assertEqual(livres.rechercher(" "), [])
        livres.supprimer(a["id"])
        self.assertEqual(livres.rechercher("economie"), [])
