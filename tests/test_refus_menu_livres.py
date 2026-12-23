from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch, call
import stockage, livres, menu_livres


class RefusMenuLivres(TestCase):
    def test_numero_invalide_et_retrait_pendant_pret(self):
        with TemporaryDirectory() as dossier, patch.object(stockage, "DOSSIER", Path(dossier)):
            livres.ajouter("Le monde", "Awa")
            stockage.enregistrer("emprunts", [{
                "id": 1, "livre_id": 1, "membre_id": 1,
                "debut": "2026-12-21", "echeance": "2026-12-27", "retour": None,
            }])
            original = stockage.chemin("livres").read_bytes()
            actions = ["4", "abc", "5", "?", "5", "1", "oui", "0"]
            with patch("builtins.input", side_effect=actions), patch("builtins.print") as sortie:
                menu_livres.menu()
            self.assertEqual(sortie.call_args_list.count(call("Entre un numéro de livre.")), 2)
            self.assertTrue(any("actuellement emprunté" in str(x) for x in sortie.call_args_list))
            self.assertEqual(stockage.chemin("livres").read_bytes(), original)
