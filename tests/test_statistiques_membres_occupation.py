from unittest import TestCase
from unittest.mock import patch

from stats import membres_actifs, taux_occupation


class StatistiquesMembres(TestCase):
    def test_classement_compte_les_prets_rendus_et_trie_les_egalites(self):
        donnees = {
            "membres": [
                {"id": 8, "nom": "Awa"},
                {"id": 3, "nom": "Moussa"},
            ],
            "emprunts": [
                {"membre_id": 8, "retour": "2026-12-18"},
                {"membre_id": 3, "retour": None},
                {"membre_id": 8, "retour": None},
                {"membre_id": 3, "retour": "2026-12-19"},
            ],
        }
        with patch("stats.charger", side_effect=donnees.__getitem__):
            resultat = membres_actifs()

        self.assertEqual(
            resultat,
            [
                {"id": 3, "nom": "Moussa", "prets": 2},
                {"id": 8, "nom": "Awa", "prets": 2},
            ],
        )

    def test_classement_vide_sans_emprunt(self):
        donnees = {"membres": [{"id": 1, "nom": "Awa"}], "emprunts": []}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(membres_actifs(), [])

    def test_refuse_un_membre_absent_de_l_historique(self):
        donnees = {"membres": [], "emprunts": [{"membre_id": 99, "retour": None}]}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            with self.assertRaisesRegex(ValueError, "Membre absent"):
                membres_actifs()


class TauxOccupation(TestCase):
    def test_calcul_sur_les_seuls_livres_actifs(self):
        donnees = {
            "livres": [
                {"id": 1, "actif": True},
                {"id": 2, "actif": True},
                {"id": 3, "actif": False},
                {"id": 4, "actif": True},
            ],
            "emprunts": [
                {"livre_id": 1, "retour": None},
                {"livre_id": 3, "retour": None},
                {"livre_id": 4, "retour": "2026-12-20"},
            ],
        }
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(taux_occupation(), 33.33)

    def test_catalogue_vide(self):
        donnees = {"livres": [], "emprunts": []}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(taux_occupation(), 0.0)

    def test_catalogue_sans_exemplaire_actif(self):
        donnees = {
            "livres": [{"id": 7, "actif": False}],
            "emprunts": [{"livre_id": 7, "retour": None}],
        }
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(taux_occupation(), 0.0)
