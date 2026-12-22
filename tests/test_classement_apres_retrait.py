from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import stats
import stockage


class ClassementApresRetrait(TestCase):
    def test_membre_retire_absent_du_classement_sans_perte_du_pret(self):
        with TemporaryDirectory() as dossier, patch.object(stockage, "DOSSIER", Path(dossier)):
            stockage.enregistrer("livres", [{"id": 1, "titre": "Été", "actif": True}])
            lecteurs = [{"id": 1, "nom": "Ali", "actif": True},
                        {"id": 2, "nom": "Aya", "actif": True}]
            prets = [{"id": i, "livre_id": 1, "membre_id": i, "debut": debut,
                      "echeance": fin, "retour": fin}
                     for i, debut, fin in [(1, "2026-01-01", "2026-01-02"),
                                           (2, "2026-01-03", "2026-01-04")]]
            stockage.enregistrer("emprunts", prets)
            stockage.enregistrer("membres", lecteurs)
            self.assertEqual([m["id"] for m in stats.membres_actifs()], [1, 2])
            lecteurs[0]["actif"] = False
            stockage.enregistrer("membres", lecteurs)
            self.assertEqual(stats.membres_actifs(), [{"id": 2, "nom": "Aya", "prets": 1}])
            self.assertEqual(stockage.charger("emprunts"), prets)
            self.assertEqual(stats.livres_populaires()[0]["prets"], 2)
