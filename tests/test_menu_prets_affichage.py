from io import StringIO
from unittest import TestCase
from unittest.mock import patch

import menu_prets


class AffichagePrets(TestCase):
    def setUp(self):
        self.prets = [
            {
                "id": 1, "livre_id": 10, "membre_id": 20,
                "echeance": "2026-12-25", "retard": False,
            },
            {
                "id": 2, "livre_id": 11, "membre_id": 21,
                "echeance": "2026-12-18", "retard": True,
            },
        ]

    def test_liste_tous_les_prets_actifs(self):
        sortie = StringIO()
        with patch.object(menu_prets, "en_cours", return_value=self.prets), \
             patch("builtins.input", side_effect=["1", "0"]), \
             patch("sys.stdout", sortie):
            menu_prets.menu()

        texte = sortie.getvalue()
        self.assertIn("Prêt 1", texte)
        self.assertIn("Prêt 2", texte)
        self.assertIn("À jour", texte)
        self.assertIn("En retard", texte)

    def test_filtre_uniquement_les_retards(self):
        sortie = StringIO()
        with patch.object(menu_prets, "en_cours", return_value=self.prets), \
             patch("builtins.input", side_effect=["2", "0"]), \
             patch("sys.stdout", sortie):
            menu_prets.menu()

        texte = sortie.getvalue()
        self.assertIn("Prêt 2", texte)
        self.assertNotIn("Prêt 1", texte)

    def test_message_si_aucun_pret_a_afficher(self):
        sortie = StringIO()
        with patch.object(menu_prets, "en_cours", return_value=[]), \
             patch("builtins.input", side_effect=["2", "0"]), \
             patch("sys.stdout", sortie):
            menu_prets.menu()

        self.assertIn("Aucun prêt pour cette sélection.", sortie.getvalue())
