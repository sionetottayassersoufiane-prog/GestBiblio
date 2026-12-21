from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage


class Sauvegarde(TestCase):
    def test_echec_ecriture(self):
        with TemporaryDirectory() as tmp, patch.object(stockage, 'DOSSIER', Path(tmp)):
            lignes = [{"titre": "Été"}]
            stockage.enregistrer("livres", lignes)
            with patch.object(Path, 'replace', side_effect=OSError), self.assertRaises(OSError):
                stockage.enregistrer("livres", [])
            self.assertEqual(stockage.charger("livres"), lignes)
            self.assertFalse(list(Path(tmp).glob("*.tmp")))
