from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage
import livres
from emprunts import emprunter, retourner


class Chevauchement(TestCase):
    def setUp(self):
        self.dossier = TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        patcher = patch.object(stockage, "DOSSIER", Path(self.dossier.name))
        patcher.start()
        self.addCleanup(patcher.stop)
        stockage.enregistrer("membres", [{"id": 1, "actif": True}])
        self.livre = livres.ajouter("Été", "Awa")

    def test_refuse_periode_chevauchante_apres_retour_sans_ecriture(self):
        ancien = emprunter(self.livre["id"], 1, "2026-01-01", "2026-01-10")
        retourner(ancien["id"], "2026-01-04")
        avant = stockage.charger("emprunts")

        with self.assertRaisesRegex(ValueError, "chevauch"):
            emprunter(self.livre["id"], 1, "2026-01-02", "2026-01-03")

        self.assertEqual(stockage.charger("emprunts"), avant)

    def test_autorise_un_nouveau_pret_le_jour_du_retour(self):
        ancien = emprunter(self.livre["id"], 1, "2026-01-01", "2026-01-10")
        retourner(ancien["id"], "2026-01-04")
        suite = emprunter(self.livre["id"], 1, "2026-01-04", "2026-01-06")
        self.assertNotEqual(suite["id"], ancien["id"])
        self.assertEqual(stockage.charger("emprunts")[0]["retour"], suite["debut"])
        with self.assertRaisesRegex(ValueError, "déjà emprunté"):
            emprunter(self.livre["id"], 1, "2026-01-04", "2026-01-06")

    def test_autorise_periode_apres_le_retour(self):
        ancien = emprunter(self.livre["id"], 1, "2026-01-01", "2026-01-10")
        retourner(ancien["id"], "2026-01-04")

        nouveau = emprunter(self.livre["id"], 1, "2026-01-05", "2026-01-08")
        self.assertEqual(nouveau["debut"], "2026-01-05")

    def test_autorise_chevauchement_pour_un_autre_livre(self):
        ancien = emprunter(self.livre["id"], 1, "2026-01-01", "2026-01-10")
        retourner(ancien["id"], "2026-01-04")
        autre_livre = livres.ajouter("Hiver", "Moussa")

        nouveau = emprunter(autre_livre["id"], 1, "2026-01-02", "2026-01-06")

        self.assertEqual(nouveau["livre_id"], autre_livre["id"])
        self.assertEqual(nouveau["debut"], "2026-01-02")
