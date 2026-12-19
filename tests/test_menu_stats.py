from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import menu_stats


class Affichage(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_actualisation(self):
        with patch("menu_stats.stats.taux_occupation", side_effect=[50, 0]), patch(
            "builtins.input", side_effect=["1", "0"]
        ), patch("builtins.print") as sortie:
            menu_stats.menu()
        sortie.assert_any_call("Occupation du catalogue : 50 %")
        sortie.assert_any_call("Occupation du catalogue : 0 %")
