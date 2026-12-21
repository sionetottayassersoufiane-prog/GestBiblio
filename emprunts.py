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


def retourner(emprunt_id, retour):
    """Clôture un prêt par son identifiant et conserve son historique."""
    lignes = charger("emprunts")
    for fiche in lignes:
        if fiche["id"] != emprunt_id:
            continue
        if fiche["retour"] is not None:
            raise ValueError("Ce livre a déjà été rendu pour ce prêt")
        try:
            jour = date.fromisoformat(retour)
            if jour.isoformat() != retour:
                raise ValueError
        except (ValueError, TypeError) as erreur:
            raise ValueError("Date de retour attendue au format AAAA-MM-JJ") from erreur
        if jour < date.fromisoformat(fiche["debut"]):
            raise ValueError("Retour antérieur au début du prêt")
        fiche["retour"] = jour.isoformat()
        enregistrer("emprunts", lignes)
        return fiche
    raise ValueError("Emprunt inconnu")
