from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage
import menu_stats


class Affichage(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_actualisation(self):
        with patch("menu_stats.stats.taux_occupation", side_effect=[50, 0]), patch(
            "builtins.input", side_effect=["1", "0"]
        ), patch("builtins.print") as sortie:
            menu_stats.menu()
        sortie.assert_any_call("Occupation du catalogue : 50 %")
        sortie.assert_any_call("Occupation du catalogue : 0 %")

    def test_affiche_les_trois_indicateurs(self):
        with patch(
            "menu_stats.stats.livres_populaires",
            return_value=[{"id": 4, "titre": "Les Misérables", "prets": 7}],
        ), patch(
            "menu_stats.stats.membres_actifs",
            return_value=[{"id": 2, "nom": "Awa", "prets": 5}],
        ), patch("menu_stats.stats.taux_occupation", return_value=25.5), patch(
            "builtins.input", side_effect=["0"]
        ), patch("builtins.print") as sortie:
            menu_stats.menu()

        sortie.assert_any_call(4, "Les Misérables", 7)
        sortie.assert_any_call(2, "Awa", 5)
        sortie.assert_any_call("Occupation du catalogue : 25.5 %")

    def test_refuse_un_choix_invalide_puis_revient(self):
        with patch("builtins.input", side_effect=["x", "0"]), patch(
            "builtins.print"
        ) as sortie:
            menu_stats.menu()

        sortie.assert_any_call("Choisis 1 ou 0.")

    def test_signale_une_erreur_de_donnees_sans_planter_le_menu(self):
        with patch(
            "menu_stats.stats.livres_populaires",
            side_effect=ValueError("Fichier illisible"),
        ), patch("builtins.input", side_effect=["0"]), patch(
            "builtins.print"
        ) as sortie:
            menu_stats.menu()

        sortie.assert_any_call("Fichier illisible")

    def test_actualisation_reflete_un_retour_reel(self):
        stockage.enregistrer(
            "livres",
            [
                {"id": 1, "titre": "Été", "actif": True},
                {"id": 2, "titre": "Hiver", "actif": True},
            ],
        )
        stockage.enregistrer("membres", [{"id": 1, "nom": "Awa"}])
        stockage.enregistrer(
            "emprunts",
            [{"id": 1, "livre_id": 1, "membre_id": 1, "retour": None}],
        )

        appels = 0

        def choisir(_invite):
            nonlocal appels
            appels += 1
            if appels == 1:
                stockage.enregistrer(
                    "emprunts",
                    [{"id": 1, "livre_id": 1, "membre_id": 1, "retour": "2026-12-20"}],
                )
                return "1"
            return "0"

        with patch("builtins.input", side_effect=choisir), patch(
            "builtins.print"
        ) as sortie:
            menu_stats.menu()

        taux = [
            appel.args[0]
            for appel in sortie.call_args_list
            if appel.args and isinstance(appel.args[0], str)
            and appel.args[0].startswith("Occupation du catalogue")
        ]
        self.assertEqual(
            taux,
            ["Occupation du catalogue : 50 %", "Occupation du catalogue : 0 %"],
        )
        sortie.assert_any_call(1, "Été", 1)
        sortie.assert_any_call(1, "Awa", 1)
