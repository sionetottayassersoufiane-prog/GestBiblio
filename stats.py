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
