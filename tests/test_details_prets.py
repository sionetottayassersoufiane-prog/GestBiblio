from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stockage
import livres
from emprunts import emprunter, retourner, en_cours, details


class Disponibilite(TestCase):
    def test_details_des_prets_ouverts(self):
        with TemporaryDirectory() as dossier, patch.object(stockage, "DOSSIER", Path(dossier)):
            stockage.enregistrer("membres", [{"id": 1, "nom": "Ali", "actif": True}])
            livre = livres.ajouter("Pluie", "Awa")
            pret = emprunter(livre["id"], 1, "2026-12-10", "2026-12-15")

            fiches = details(en_cours())
            self.assertEqual(len(fiches), 1)
            self.assertEqual(fiches[0]["id"], pret["id"])
            self.assertEqual(fiches[0]["titre"], "Pluie")
            self.assertEqual(fiches[0]["nom"], "Ali")

            retourner(pret["id"], "2026-12-14")
            self.assertEqual(details(en_cours()), [])

    def test_details_ne_modifie_pas_les_prets_recus(self):
        with TemporaryDirectory() as dossier, patch.object(stockage, "DOSSIER", Path(dossier)):
            stockage.enregistrer("membres", [{"id": 1, "nom": "Ali", "actif": True}])
            livre = livres.ajouter("Pluie", "Awa")
            emprunter(livre["id"], 1, "2026-12-10", "2026-12-15")
            prets = en_cours("2026-12-12")
            avant = [dict(pret) for pret in prets]

            enrichis = details(prets)

            self.assertEqual(prets, avant)
            self.assertIn("retard", enrichis[0])
            self.assertEqual(enrichis[0]["titre"], "Pluie")
