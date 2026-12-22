from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage


class RechercheFiche(TestCase):
    def test_trouver_retourne_une_fiche_active(self):
        with TemporaryDirectory() as tmp, patch.object(stockage, "DOSSIER", Path(tmp)):
            stockage.enregistrer(
                "membres",
                [{"id": 3, "nom": "Aïcha", "actif": True}],
            )

            self.assertEqual(
                stockage.trouver("membres", 3),
                {"id": 3, "nom": "Aïcha", "actif": True},
            )

    def test_trouver_considerer_une_fiche_sans_statut_comme_active(self):
        with TemporaryDirectory() as tmp, patch.object(stockage, "DOSSIER", Path(tmp)):
            stockage.enregistrer("livres", [{"id": 4, "titre": "Livre ancien"}])

            self.assertEqual(
                stockage.trouver("livres", 4),
                {"id": 4, "titre": "Livre ancien"},
            )

    def test_trouver_refuse_une_fiche_inactive_ou_inconnue(self):
        with TemporaryDirectory() as tmp, patch.object(stockage, "DOSSIER", Path(tmp)):
            stockage.enregistrer(
                "membres",
                [{"id": 3, "nom": "Aïcha", "actif": False}],
            )

            with self.assertRaisesRegex(ValueError, "inconnu ou inactif"):
                stockage.trouver("membres", 3)
            with self.assertRaisesRegex(ValueError, "inconnu ou inactif"):
                stockage.trouver("membres", 99)
