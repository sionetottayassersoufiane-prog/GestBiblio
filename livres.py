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


def modifier(numero, titre, auteur):
    lignes = charger(NOM)
    valeurs = champs(titre, auteur)
    for fiche in lignes:
        if fiche["id"] == numero and fiche["actif"]:
            fiche.update(valeurs)
            enregistrer(NOM, lignes)
            return fiche
    raise ValueError("Livre inconnu ou inactif")


def supprimer(numero):
    lignes = charger(NOM)
    for fiche in lignes:
        if fiche["id"] == numero and fiche["actif"]:
            if any(e["livre_id"] == numero and e["retour"] is None
                   for e in charger("emprunts")):
                raise ValueError("Livre actuellement emprunté")
            fiche["actif"] = False
            enregistrer(NOM, lignes)
            return fiche
    raise ValueError("Livre inconnu ou inactif")
