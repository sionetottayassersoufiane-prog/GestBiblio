from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import membres
import menu_membres
import stockage


class TestMenuMembres(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_parcours_inscription_modification_liste_et_desinscription(self):
        actions = [
            "2", "  ", "2", "Ali",
            "3", "abc", "3", "1", "Aya",
            "1", "4", "1", "non", "4", "1", "oui", "0",
        ]
        with patch("builtins.input", side_effect=actions), patch("builtins.print"):
            menu_membres.menu()

        self.assertEqual(membres.lister(), [])
        self.assertEqual(
            stockage.charger("membres"),
            [{"id": 1, "nom": "Aya", "actif": False}],
        )
