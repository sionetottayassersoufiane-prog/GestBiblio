from stockage import charger, enregistrer, prochain, trouver

NOM = "membres"


def champs(nom):
    if not isinstance(nom, str) or not nom.strip():
        raise ValueError("Le nom est obligatoire")
    return {"nom": nom.strip()}


def inscrire(nom):
    lignes = charger(NOM)
    fiche = dict(id=prochain(lignes), actif=True, **champs(nom))
    enregistrer(NOM, lignes + [fiche])
    return fiche


def lister():
    return [x for x in charger(NOM) if x["actif"]]


def modifier(id, nom):
    lignes = charger(NOM)
    for fiche in lignes:
        if fiche["id"] == id and fiche["actif"]:
            fiche.update(champs(nom))
            enregistrer(NOM, lignes)
            return fiche
    raise ValueError("Membre inconnu ou inactif")


def desinscrire(id):
    trouver(NOM, id)
    if any(x["membre_id"] == id and x["retour"] is None for x in charger("emprunts")):
        raise ValueError("Prêt en cours")
    lignes = charger(NOM)
    fiche = next(x for x in lignes if x["id"] == id)
    fiche["actif"] = False
    enregistrer(NOM, lignes)
    return fiche
