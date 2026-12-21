from stockage import charger, enregistrer, prochain, trouver

NOM = "membres"


def champs(nom):
    valeurs = {"nom": nom.strip()}
    if not all(valeurs.values()):
        raise ValueError("Tous les champs sont obligatoires")
    return valeurs


def inscrire(nom):
    if not nom or not nom.strip():
        raise ValueError("Le nom est obligatoire")

    lignes = charger(NOM)
    fiche = dict(id=prochain(lignes), actif=True, **champs(nom))
    enregistrer(NOM, lignes + [fiche])
    return fiche


def modifier(id, nom):
    valeurs = champs(nom)
    trouver(NOM, id)
    lignes = charger(NOM)
    fiche = next(x for x in lignes if x["id"] == id and x.get("actif", True))
    fiche.update(valeurs)
    enregistrer(NOM, lignes)
    return fiche


def lister():
    return [x for x in charger(NOM) if x["actif"]]


def desinscrire(id):
    trouver(NOM, id)
    if any(x["membre_id"] == id and x["retour"] is None for x in charger("emprunts")):
        raise ValueError("Prêt en cours")
    lignes = charger(NOM)
    fiche = next(x for x in lignes if x["id"] == id)
    fiche["actif"] = False
    enregistrer(NOM, lignes)
    return fiche
