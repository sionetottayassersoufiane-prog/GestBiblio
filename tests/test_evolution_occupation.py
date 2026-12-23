from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage
import livres
import membres
import emprunts
import stats


class EvolutionOccupation(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        cible = patch.object(stockage, "DOSSIER", Path(dossier.name))
        cible.start()
        self.addCleanup(cible.stop)

    def test_deux_prets_puis_retours(self):
        self.assertEqual(stats.taux_occupation(), 0)
        for i in range(8):
            livres.ajouter(str(i), "Ali")
        for nom in ["Awa", "Bao"]:
            membres.inscrire(nom)
        for i in [2, 1]:
            emprunts.emprunter(i, i, "2026-01-01", "2026-01-07")
        self.assertEqual(stats.taux_occupation(), 25)
        emprunts.retourner(1, "2026-01-03")
        self.assertEqual(stats.taux_occupation(), 12.5)
        emprunts.retourner(2, "2026-01-04")
        self.assertEqual(stats.taux_occupation(), 0)
        self.assertEqual([(x["id"], x["prets"]) for x in stats.membres_actifs()],
                         [(1, 1), (2, 1)])
