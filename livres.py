from stockage import charger, enregistrer, prochain

NOM = "livres"


def champs(titre, auteur):
    valeurs = {"titre": titre.strip(), "auteur": auteur.strip()}
    if not all(valeurs.values()):
        raise ValueError("Tous les champs sont obligatoires")
    return valeurs


def ajouter(titre, auteur):
    lignes = charger(NOM)
    fiche = dict(id=prochain(lignes), actif=True, **champs(titre, auteur))
    enregistrer(NOM, lignes + [fiche])
    return fiche


def lister():
    return [x for x in charger(NOM) if x["actif"]]
