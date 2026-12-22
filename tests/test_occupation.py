from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import stats


class Indicateurs(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_vide(self):
        self.assertEqual(stats.taux_occupation(), 0)
        self.assertEqual(stats.membres_actifs(), [])
        self.assertEqual(stats.livres_populaires(), [])

    def test_retour_et_egalite(self):
        stockage.enregistrer("livres", [{"id": i, "actif": i <= 8} for i in range(1, 10)])
        stockage.enregistrer("membres", [{"id": i, "nom": "Ali"} for i in (2, 1)])
        prets = [{"livre_id": i, "membre_id": i, "retour": None} for i in (2, 1)]
        stockage.enregistrer("emprunts", prets)
        self.assertEqual(stats.taux_occupation(), 25)
        self.assertEqual([x["id"] for x in stats.membres_actifs()], [1, 2])
        prets[0]["retour"] = "2026-12-19"
        stockage.enregistrer("emprunts", prets)
        self.assertEqual(stats.taux_occupation(), 12.5)
        self.assertEqual(len(stats.membres_actifs()), 2)
