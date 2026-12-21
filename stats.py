"""Classement par exemplaire, y compris les prêts déjà rendus."""
from collections import Counter
from stockage import charger


def livres_populaires():
    livres = {x["id"]: x["titre"] for x in charger("livres")}
    compte = Counter(p["livre_id"] for p in charger("emprunts"))
    resultat = []
    for numero, total in sorted(compte.items(), key=lambda x: (-x[1], x[0])):
        if numero not in livres:
            raise ValueError(f"Exemplaire absent de l'historique : {numero}")
        resultat.append({"id": numero, "titre": livres[numero], "prets": total})
    return resultat


def membres_actifs():
    """Nombre de prêts historiques des membres actifs. À égalité, numéro croissant."""
    noms = {
        m["id"]: m["nom"]
        for m in charger("membres")
        if m.get("actif", True)
    }
    compte = Counter(p["membre_id"] for p in charger("emprunts"))
    resultat = []
    for numero, total in sorted(compte.items(), key=lambda x: (-x[1], x[0])):
        if numero not in noms:
            # Un membre inactif peut rester dans l'historique sans figurer au classement.
            continue
        resultat.append({"id": numero, "nom": noms[numero], "prets": total})
    return resultat


def taux_occupation():
    livres = {x["id"] for x in charger("livres") if x["actif"]}
    if not livres:
        return 0.0
    occupes = {p["livre_id"] for p in charger("emprunts") if p["retour"] is None}
    return round(100 * len(occupes & livres) / len(livres), 2)
