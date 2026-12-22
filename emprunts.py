from datetime import date
from stockage import charger, enregistrer, prochain, trouver


def _date(valeur):
    try:
        jour = date.fromisoformat(valeur)
        if jour.isoformat() != valeur:
            raise ValueError
        return jour
    except (TypeError, ValueError) as erreur:
        raise ValueError("Date attendue au format AAAA-MM-JJ") from erreur


def emprunter(livre_id, membre_id, debut, echeance):
    trouver("livres", livre_id)
    trouver("membres", membre_id)
    d = _date(debut)
    e = _date(echeance)
    if e < d:
        raise ValueError("Échéance antérieure au début")
    lignes = charger("emprunts")
    for ancien in lignes:
        if ancien["livre_id"] != livre_id:
            continue
        if ancien["retour"] is None:
            raise ValueError("Livre déjà emprunté")
        debut_ancien = _date(ancien["debut"])
        retour_ancien = _date(ancien["retour"])
        if d < retour_ancien and e >= debut_ancien:
            raise ValueError("Période d'emprunt chevauchante")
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
        jour = _date(retour)
        if jour < date.fromisoformat(fiche["debut"]):
            raise ValueError("Retour antérieur au début du prêt")
        fiche["retour"] = jour.isoformat()
        enregistrer("emprunts", lignes)
        return fiche
    raise ValueError("Emprunt inconnu")


def rendre(emprunt_id, retour):
    return retourner(emprunt_id, retour)


def en_cours(reference=None):
    jour = reference or date.today()
    if isinstance(jour, str):
        jour = _date(jour)
    return [dict(p, retard=_date(p["echeance"]) < jour)
            for p in charger("emprunts") if p["retour"] is None]


def en_retard(reference=None):
    return [p for p in en_cours(reference) if p["retard"]]


def details(prets):
    """Ajoute le titre du livre et le nom du membre à chaque prêt actif."""
    import livres

    titres = {fiche["id"]: fiche["titre"] for fiche in livres.lister()}
    noms = {
        fiche["id"]: fiche["nom"]
        for fiche in charger("membres")
        if fiche.get("actif", True)
    }
    return [
        dict(pret, titre=titres[pret["livre_id"]], nom=noms[pret["membre_id"]])
        for pret in prets
    ]
