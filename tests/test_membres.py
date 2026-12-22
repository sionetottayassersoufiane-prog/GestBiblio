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

        p = patch.object(stockage, "DOSSIER", Path(tmp.name))
        p.start()
        self.addCleanup(p.stop)

    def test_homonymes(self):
        a = membres.inscrire("Awa")
        b = membres.inscrire("Awa")

        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(membres.lister(), [a, b])

        with self.assertRaises(ValueError):
            membres.inscrire("  ")

    def test_modifier_le_bon_homonyme_conserve_le_numero(self):
        a = membres.inscrire("Awa")
        b = membres.inscrire("Awa")

        modifie = membres.modifier(b["id"], "Awa Traore")

        self.assertEqual(modifie["id"], b["id"])
        self.assertEqual(modifie["nom"], "Awa Traore")
        self.assertEqual(membres.lister(), [a, modifie])

    def test_modifier_nettoie_espaces_autour_du_nom(self):
        a = membres.inscrire("Ali")

        modifie = membres.modifier(a["id"], "  Ali Traore  ")

        self.assertEqual(modifie["nom"], "Ali Traore")
        self.assertEqual(modifie["id"], a["id"])

    def test_refuse_nom_vide_sans_modifier_la_fiche(self):
        a = membres.inscrire("Ali")

        with self.assertRaises(ValueError):
            membres.modifier(a["id"], "  ")

        self.assertEqual(membres.lister()[0]["nom"], "Ali")

    def test_retrait_bloque_pendant_pret_puis_accepte_apres_retour(self):
        a = membres.inscrire("Ali")
        pret = {"membre_id": a["id"], "retour": None}
        stockage.enregistrer("emprunts", [pret])

        with self.assertRaises(ValueError):
            membres.desinscrire(a["id"])

        pret["retour"] = "2026-12-18"
        stockage.enregistrer("emprunts", [pret])
        membres.desinscrire(a["id"])

        self.assertFalse(membres.lister())
        self.assertEqual(stockage.charger("emprunts"), [pret])
        self.assertNotEqual(membres.inscrire("Ali")["id"], a["id"])

    def test_fiche_retiree_non_modifiable_et_historique_conserve(self):
        a = membres.inscrire("Mariam")
        pret = {"membre_id": a["id"], "retour": "2026-12-18"}
        stockage.enregistrer("emprunts", [pret])
        membres.desinscrire(a["id"])

        with self.assertRaises(ValueError):
            membres.modifier(a["id"], "Mariam nouvelle")

        self.assertEqual(stockage.charger("emprunts"), [pret])
        fiche = stockage.charger("membres")[0]
        self.assertEqual(fiche["nom"], "Mariam")
        self.assertFalse(fiche["actif"])
