import os, subprocess, sys, tempfile
from pathlib import Path
import stockage as s, livres as l, membres as m, emprunts as e
from unittest import TestCase

def refus(collection, action, *args):
    avant = s.chemin(collection).read_bytes()
    with TestCase().assertRaises(ValueError):
        action(*args)
    assert avant == s.chemin(collection).read_bytes()

with tempfile.TemporaryDirectory() as dossier:
    s.DOSSIER = Path(dossier)
    a, b = [l.ajouter("Été", "Aïcha") for _ in range(2)]
    assert a["id"] != b["id"] and l.rechercher("AÏCHA") == [a,b]
    refus("livres", l.ajouter, "", "Aïcha")
    x,y = m.inscrire("Kaboré"),m.inscrire("Kaboré")
    m.desinscrire(y["id"])
    assert m.lister() == [x]
    refus("membres", m.inscrire, "  ")
    debut, fin = "2026-12-18", "2026-12-19"
    pret = e.emprunter(a["id"], x["id"], debut, fin)
    refus("membres", m.desinscrire, x["id"])
    assert s.charger("emprunts") == [pret]
    refus("emprunts", e.emprunter, a["id"], x["id"], debut, fin)
    refus("emprunts", e.emprunter, b["id"], x["id"], fin, debut)
    e.retourner(pret["id"],fin)
    assert s.charger("emprunts")[0]["retour"] == fin
    subprocess.run([sys.executable,"-B","-c","import livres; assert livres.lister()[0] == " + repr(a)], env=dict(os.environ, GESTBIBLIO_DATA=dossier), check=True)
    s.chemin("livres").write_bytes(b"[{")
    refus("livres",s.charger,"livres")
    import stats
    with tempfile.TemporaryDirectory() as vide:
        s.DOSSIER = Path(vide)
        assert stats.taux_occupation()==0 and not stats.livres_populaires() and not stats.membres_actifs()
        l.ajouter("A","Ali")
        l.ajouter("B","Ali")
        m.inscrire("Awa")
        essai=e.emprunter(1,1,debut,fin)
        assert stats.taux_occupation()==50
        assert not e.en_retard(fin) and len(e.en_retard("2026-12-20")) == 1
        e.rendre(essai["id"],fin)
        assert not e.en_cours("2026-12-20") and not e.en_retard("2026-12-20")
        assert stats.taux_occupation()==0 and stats.livres_populaires()[0]["prets"]==1
    print("12 scénarios vérifiés sur données fictives")
