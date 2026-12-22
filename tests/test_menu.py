from unittest import TestCase
from unittest.mock import Mock, call, patch
import main


class Saisie(TestCase):
    def test_reprise(self):
        with patch("builtins.input", side_effect=["", "abc", "-1", "5", "0"]), patch("builtins.print") as sortie:
            main.main()
            self.assertEqual(sortie.call_args_list.count(call("Choisis un numéro de 0 à 4.")), 4)

    def test_chaque_rubrique_revient_a_accueil(self):
        choix = ["9", "1", "2", "3", "4", "0"]
        noms = ["menu_livres", "menu_membres", "menu_prets", "menu_stats"]
        modules = [Mock() for _ in noms]
        with patch("main.import_module", side_effect=modules) as charger, \
                patch("builtins.input", side_effect=choix), patch("builtins.print") as sortie:
            main.main()
        self.assertEqual(charger.call_args_list, [call(nom) for nom in noms])
        for module in modules:
            module.menu.assert_called_once_with()
        self.assertEqual(sortie.call_args_list.count(call("\nGESTBIBLIO")), 6)
        sortie.assert_any_call("Choisis un numéro de 0 à 4.")

    def test_demarrage(self):
        stockage = Mock()
        with patch.dict("sys.modules", {"stockage": stockage}), patch("main.main") as menu:
            self.assertEqual(main.demarrer(), 0)
            self.assertEqual(stockage.charger.call_args_list, [call("livres"), call("membres"), call("emprunts")])
            menu.assert_called_once_with()

    def test_arret_si_fichier_invalide(self):
        stockage = Mock()
        stockage.charger.side_effect = ValueError("JSON invalide")
        with patch.dict("sys.modules", {"stockage": stockage}), patch("main.main") as menu, patch("builtins.print"):
            self.assertEqual(main.demarrer(), 1)
            menu.assert_not_called()
