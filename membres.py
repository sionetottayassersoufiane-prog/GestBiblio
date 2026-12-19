from stockage import charger, enregistrer, prochain, trouver

NOM = "membres"


def champs(nom):
    valeurs = {"nom": nom.strip()}
    if not all(valeurs.values()):
        raise ValueError("Tous les champs sont obligatoires")
    return valeurs


def inscrire(nom):
    lignes = charger(NOM)
    fiche = dict(id=prochain(lignes), actif=True, **champs(nom))
    enregistrer(NOM, lignes + [fiche])
    return fiche


def lister():
    return [x for x in charger(NOM) if x["actif"]]


def modifier(id, nom):
    lignes = charger(NOM)
    valeurs = champs(nom)
    for fiche in lignes:
        if fiche["id"] == id and fiche["actif"]:
            fiche.update(valeurs)
            enregistrer(NOM, lignes)
            return fiche
    raise ValueError("Membre inconnu ou inactif")


def desinscrire(id):
    trouver(NOM, id)
    if any(p["membre_id"] == id and p["retour"] is None for p in charger("emprunts")):
        raise ValueError("Ce membre a encore un livre à rendre.")
    lignes = charger(NOM)
    fiche = next(m for m in lignes if m["id"] == id)
    fiche["actif"] = False
    enregistrer(NOM, lignes)
    return fiche
