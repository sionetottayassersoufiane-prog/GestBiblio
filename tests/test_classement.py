from unittest import TestCase
from unittest.mock import patch

from stats import livres_populaires


class Classement(TestCase):
    def test_classement(self):
        donnees = {"livres": [], "emprunts": []}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(livres_populaires(), [])
            donnees["livres"] = [
                {"id": i, "titre": "A", "actif": i != 2} for i in (3, 2, 1)
            ]
            donnees["emprunts"] = [
                {"livre_id": i, "retour": "2026-12-18"} for i in (3, 2, 1)
            ]
            donnees["emprunts"].append({"livre_id": 3, "retour": None})
            self.assertEqual(
                [(x["id"], x["prets"]) for x in livres_populaires()],
                [(3, 2), (1, 1), (2, 1)],
            )

    def test_refuse_un_exemplaire_absent_du_catalogue(self):
        donnees = {
            "livres": [{"id": 1, "titre": "Été", "actif": True}],
            "emprunts": [{"livre_id": 99, "retour": None}],
        }
        with patch("stats.charger", side_effect=donnees.__getitem__):
            with self.assertRaisesRegex(ValueError, "Exemplaire absent"):
                livres_populaires()
