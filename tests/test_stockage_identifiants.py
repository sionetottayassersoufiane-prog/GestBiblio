from unittest import TestCase

import stockage


class Identifiants(TestCase):
    def test_prochain_retourne_un_pour_une_liste_vide(self):
        self.assertEqual(stockage.prochain([]), 1)

    def test_prochain_retourne_un_plus_grand_identifiant(self):
        lignes = [
            {"id": 8, "titre": "Livre B"},
            {"id": 2, "titre": "Livre A"},
            {"id": 5, "titre": "Livre C"},
        ]

        self.assertEqual(stockage.prochain(lignes), 9)
