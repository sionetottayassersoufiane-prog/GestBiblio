import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import stockage
from livres import ajouter, rechercher, supprimer


class Recherche(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)
        self.a = ajouter("Un été à Ouaga", "Aïcha")
        self.b = ajouter("Un été à Ouaga", "Aïcha")

    def test_titre_et_exemplaires(self):
        self.assertEqual(rechercher(" ÉTÉ à "), [self.a, self.b])

    def test_auteur_et_retrait(self):
        supprimer(self.a["id"])
        self.assertEqual(rechercher("ÏCH"), [self.b])

    def test_aucun_resultat(self):
        self.assertEqual(rechercher("absent"), [])
        self.assertEqual(rechercher("  "), [])
