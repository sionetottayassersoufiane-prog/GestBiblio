from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
from shutil import copy2


class Restauration(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_restauration_isolee(self):
        donnees = {"livres": [{"id": 1, "titre": "Été", "auteur": "Ali", "actif": True}],
                   "membres": [{"id": 2, "nom": "Aïcha", "actif": True}],
                   "emprunts": [{"id": 3, "livre_id": 1, "membre_id": 2,
                                 "debut": "2026-12-18", "echeance": "2026-12-21", "retour": None}]}
        with TemporaryDirectory() as sauvegarde, TemporaryDirectory() as copie:
            for nom, lignes in donnees.items():
                stockage.enregistrer(nom, lignes)
                source = stockage.chemin(nom)
                fichier = copy2(source, sauvegarde)
                destination = copy2(fichier, copie)
                self.assertEqual(source.read_bytes(), Path(destination).read_bytes())
            with patch.object(stockage, "DOSSIER", Path(copie)):
                self.assertEqual({nom: stockage.charger(nom) for nom in donnees}, donnees)
