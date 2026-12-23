from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage


class Enregistrement(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.dossier = Path(dossier.name)
        patcher = patch.object(stockage, "DOSSIER", self.dossier)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_enregistrer_conserve_les_accents_et_remplace_la_collection(self):
        stockage.enregistrer("livres", [{"id": 1, "titre": "L'été à Ouagadougou"}])
        stockage.enregistrer("livres", [{"id": 2, "titre": "Économie et société"}])

        self.assertEqual(
            stockage.charger("livres"),
            [{"id": 2, "titre": "Économie et société"}],
        )
        self.assertIn("Économie", stockage.chemin("livres").read_text(encoding="utf-8"))

    def test_enregistrer_refuse_une_collection_invalide_sans_ecraser(self):
        stockage.enregistrer("membres", [{"id": 1, "nom": "Aïcha"}])
        fichier = stockage.chemin("membres")
        contenu_initial = fichier.read_text(encoding="utf-8")

        for valeur in ({"id": 2}, [{"id": 2}, "invalide"], None):
            with self.subTest(valeur=valeur), self.assertRaises(ValueError):
                stockage.enregistrer("membres", valeur)
            self.assertEqual(fichier.read_text(encoding="utf-8"), contenu_initial)

    def test_echec_remplacement_conserve_le_fichier_et_nettoie_le_temporaire(self):
        stockage.enregistrer("emprunts", [{"id": 1, "retour": None}])
        fichier = stockage.chemin("emprunts")
        contenu_initial = fichier.read_text(encoding="utf-8")

        with patch.object(Path, "replace", side_effect=OSError("échec simulé")):
            with self.assertRaises(OSError):
                stockage.enregistrer("emprunts", [{"id": 2, "retour": None}])

        self.assertEqual(fichier.read_text(encoding="utf-8"), contenu_initial)
        self.assertEqual(list(self.dossier.glob("*.tmp")), [])

    def test_echec_serialisation_conserve_le_fichier_existant(self):
        stockage.enregistrer("livres", [{"id": 1, "titre": "Livre initial"}])
        fichier = stockage.chemin("livres")
        contenu_initial = fichier.read_text(encoding="utf-8")

        with self.assertRaises(TypeError):
            stockage.enregistrer("livres", [{"id": 2, "metadata": {1, 2, 3}}])

        self.assertEqual(fichier.read_text(encoding="utf-8"), contenu_initial)
        self.assertEqual(list(self.dossier.glob("*.tmp")), [])
