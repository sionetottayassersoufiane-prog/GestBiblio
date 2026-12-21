from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import menu_livres
import livres


class Catalogue(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_parcours(self):
        saisies = ["3", "Été", "Ali", "1", "2", "ALI", "4", "1", "Hiver", "Awa",
                   "5", "1", "non", "5", "1", "oui", "0"]
        with patch("builtins.input", side_effect=saisies), patch("builtins.print") as sortie:
            menu_livres.menu()
        self.assertEqual(livres.lister(), [])
        self.assertEqual(stockage.charger("livres")[0]["titre"], "Hiver")
        self.assertEqual(sum("Été" in str(c) for c in sortie.call_args_list), 3)
