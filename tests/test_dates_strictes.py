from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import emprunts


class Dates(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_retard_et_retour(self):
        for col in ("livres", "membres"):
            stockage.enregistrer(col, [{"id": 1, "actif": True}])
        for date in ("20261218", "2026-W51-5", "2026-02-30", None):
            with self.assertRaises(ValueError):
                emprunts.emprunter(1, 1, date, "2026-12-19")
        self.assertEqual(stockage.charger("emprunts"), [])
        p = emprunts.emprunter(1, 1, "2026-12-18", "2026-12-19")
        self.assertFalse(emprunts.en_retard("2026-12-19"))
        self.assertEqual(len(emprunts.en_retard("2026-12-20")), 1)
        emprunts.rendre(p["id"], "2026-12-19")
        self.assertEqual(emprunts.en_cours("2026-12-20"), [])
