from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
from datetime import date
import menu_prets


class Prets(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_limite(self):
        stockage.enregistrer("livres", [{"id": 1, "actif": True}])
        stockage.enregistrer("membres", [{"id": 2, "actif": True}])
        with patch("builtins.input", side_effect=["3","1","2","2026-12-18","2026-12-19","1","2","0"]), patch("builtins.print"):
            menu_prets.menu()
        self.assertFalse(menu_prets.en_cours(date(2026, 12, 19))[0]["retard"])
        self.assertTrue(menu_prets.en_cours(date(2026, 12, 20))[0]["retard"])
        with patch("builtins.input", side_effect=["4","1","2026-12-21","0"]), patch("builtins.print"):
            menu_prets.menu()
        self.assertEqual(menu_prets.en_cours(date(2026, 12, 22)), [])
