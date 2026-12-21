from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import stockage
import membres


class Membres(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = patch.object(stockage, 'DOSSIER', Path(tmp.name))
        p.start()
        self.addCleanup(p.stop)

    def test_homonymes(self):
        a = membres.inscrire('Awa')
        b = membres.inscrire('Awa')
        self.assertNotEqual(a['id'], b['id'])
        self.assertEqual(membres.lister(), [a, b])
        with self.assertRaises(ValueError):
            membres.inscrire('  ')

    def test_retrait(self):
        a = membres.inscrire('Ali')
        self.assertEqual(membres.modifier(a['id'], 'Ali B')['id'], a['id'])
        pret = {"membre_id": a['id'], "retour": None}
        stockage.enregistrer('emprunts', [pret])
        with self.assertRaises(ValueError):
            membres.desinscrire(a['id'])
        pret['retour'] = '2026-12-18'
        stockage.enregistrer('emprunts', [pret])
        membres.desinscrire(a['id'])
        self.assertFalse(membres.lister())
        self.assertEqual(stockage.charger('emprunts'), [pret])
        self.assertNotEqual(membres.inscrire('Ali')['id'], a['id'])
