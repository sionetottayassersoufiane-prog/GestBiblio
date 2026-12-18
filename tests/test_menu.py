from unittest import TestCase
from unittest.mock import patch, call
import main


class Saisie(TestCase):
    def test_reprise(self):
        with patch("builtins.input", side_effect=["", "abc", "-1", "5", "0"]), patch("builtins.print") as sortie:
            main.main()
            self.assertEqual(sortie.call_args_list.count(call("Choisis un numéro de 0 à 4.")), 4)
