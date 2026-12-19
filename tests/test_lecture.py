from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage


class Lecture(TestCase):
    def test_lecture(self):
        with TemporaryDirectory() as tmp, patch.object(stockage, 'DOSSIER', Path(tmp)):
            fichier = Path(tmp) / 'livres.json'
            self.assertEqual(stockage.charger('livres'), [])
            fichier.write_text('[{"titre":"Été"}]', encoding='utf-8')
            self.assertEqual(stockage.charger('livres'), [{"titre": "Été"}])
            for contenu in ('{', '{}', '[42]'):
                fichier.write_text(contenu, encoding='utf-8')
                with self.assertRaises(ValueError):
                    stockage.charger('livres')
                self.assertEqual(fichier.read_text(encoding='utf-8'), contenu)
            with self.assertRaises(ValueError):
                stockage.charger('../inconnu')
