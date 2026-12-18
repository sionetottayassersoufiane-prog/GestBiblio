from datetime import date
from stockage import charger, enregistrer, prochain, trouver


def emprunter(livre_id, membre_id, debut, echeance):
    trouver("livres", livre_id)
    trouver("membres", membre_id)
    d = date.fromisoformat(debut)
    e = date.fromisoformat(echeance)
    if e < d:
        raise ValueError("Échéance antérieure au début")
    lignes = charger("emprunts")
    if any(x["livre_id"] == livre_id and x["retour"] is None for x in lignes):
        raise ValueError("Livre déjà emprunté")
    fiche = dict(id=prochain(lignes), livre_id=livre_id, membre_id=membre_id,
                 debut=d.isoformat(), echeance=e.isoformat(), retour=None)
    enregistrer("emprunts", lignes + [fiche])
    return fiche
