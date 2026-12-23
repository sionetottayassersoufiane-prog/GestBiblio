from unittest import TestCase
from unittest.mock import patch
from stats import livres_populaires, membres_actifs


class Classement(TestCase):
    def test_classement(self):
        donnees = {"livres": [], "emprunts": []}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            self.assertEqual(livres_populaires(), [])
            donnees["livres"] = [{"id": i, "titre": "A", "actif": i != 2} for i in (3, 2, 1)]
            donnees["emprunts"] = [{"livre_id": i, "retour": "2026-12-18"} for i in (3, 2, 1)]
            donnees["emprunts"].append({"livre_id": 3, "retour": None})
            self.assertEqual([(x["id"], x["prets"]) for x in livres_populaires()],
                             [(3, 2), (1, 1), (2, 1)])

    def test_membres_desinscrits_exclus_sans_effacer_historique(self):
        membres = [
            {"id": 1, "nom": "Awa", "actif": True},
            {"id": 2, "nom": "Ali", "actif": False},
            {"id": 3, "nom": "Aya"},  # Anciennes fiches sans champ actif restent compatibles.
        ]
        emprunts = [
            {"membre_id": 1, "retour": "2026-12-18"},
            {"membre_id": 2, "retour": "2026-12-19"},
            {"membre_id": 2, "retour": "2026-12-20"},
            {"membre_id": 3, "retour": "2026-12-21"},
        ]
        donnees = {"membres": membres, "emprunts": emprunts}
        with patch("stats.charger", side_effect=donnees.__getitem__):
            classement = membres_actifs()
        self.assertEqual(
            classement,
            [{"id": 1, "nom": "Awa", "prets": 1},
             {"id": 3, "nom": "Aya", "prets": 1}],
        )
        self.assertEqual(len(emprunts), 4)
        self.assertEqual([p["membre_id"] for p in emprunts].count(2), 2)
