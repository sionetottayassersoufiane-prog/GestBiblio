from unittest import TestCase
from unittest.mock import patch, call
import main


class Saisie(TestCase):
    def test_reprise(self):
        with patch("builtins.input", side_effect=["", "abc", "-1", "5", "0"]), patch("builtins.print") as sortie:
            main.main()
            self.assertEqual(sortie.call_args_list.count(call("Choisis un numéro de 0 à 4.")), 4)


    def test_demarrage(self):
        from unittest.mock import Mock
        stockage = Mock()
        with patch.dict("sys.modules", {"stockage": stockage}), patch("main.main") as menu:
            self.assertEqual(main.demarrer(), 0)
            self.assertEqual(stockage.charger.call_args_list, [call("livres"), call("membres"), call("emprunts")])
            menu.assert_called_once_with()

    def test_arret_si_fichier_invalide(self):
        from unittest.mock import Mock
        stockage = Mock()
        stockage.charger.side_effect = ValueError("JSON invalide")
        with patch.dict("sys.modules", {"stockage": stockage}), patch("main.main") as menu, patch("builtins.print"):
            self.assertEqual(main.demarrer(), 1)
            menu.assert_not_called()
