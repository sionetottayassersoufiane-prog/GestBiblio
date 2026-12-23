from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
from emprunts import emprunter
from livres import supprimer


class Disponibilite(TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        p = patch.object(stockage, "DOSSIER", Path(dossier.name))
        p.start()
        self.addCleanup(p.stop)

    def test_refus_sans_modification(self):
        for collection in ("livres", "membres"):
            stockage.enregistrer(collection, [{"id": 1, "actif": True}, {"id": 2, "actif": False}])
        dates = ("2026-12-19", "2026-12-22")
        emprunter(1, 1, *dates)
        def etat():
            return {p.name: p.read_bytes() for p in stockage.DOSSIER.iterdir()}
        avant = etat()
        for livre, membre in [(99, 1), (1, 99), (2, 1), (1, 2), (1, 1)]:
            with self.subTest(livre=livre, membre=membre):
                with self.assertRaisesRegex(ValueError, "inconnu|inactif" if (livre, membre) != (1, 1) else "déjà"):
                    emprunter(livre, membre, *dates)
                self.assertEqual(avant, etat())
        with self.assertRaises(ValueError):
            supprimer(1)
        self.assertEqual(avant, etat())
