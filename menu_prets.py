from datetime import date
from emprunts import emprunter, retourner
from stockage import charger


def en_cours(reference=None):
    jour = reference or date.today()
    return [dict(p, retard=date.fromisoformat(p["echeance"]) < jour)
            for p in charger("emprunts") if p["retour"] is None]


def numero(libelle):
    valeur = input(libelle).strip()
    if not valeur.isdecimal():
        raise ValueError("Entre un numéro.")
    return int(valeur)


def menu():
    while True:
        print("1 Prêts en cours  2 Retards  3 Prêter  4 Enregistrer un retour  0 Retour")
        choix = input("Emprunts > ").strip()
        try:
            if choix == "0":
                return
            if choix in ("1", "2"):
                prets = [p for p in en_cours() if choix == "1" or p["retard"]]
                if not prets:
                    print("Aucun prêt pour cette sélection.")
                for p in prets:
                    print(f"Prêt {p['id']}  Livre {p['livre_id']}  Membre {p['membre_id']}  "
                          f"Échéance {p['echeance']}", "En retard" if p["retard"] else "À jour")
            elif choix == "3":
                p = emprunter(numero("Livre > "), numero("Membre > "),
                              input("Début AAAA-MM-JJ > "), input("Échéance AAAA-MM-JJ > "))
                print("Prêt enregistré sous le numéro", p["id"])
            elif choix == "4":
                retourner(numero("Numéro du prêt > "), input("Retour AAAA-MM-JJ > "))
                print("Retour enregistré.")
            else:
                print("Choisis un numéro de 0 à 4.")
        except (ValueError, OSError) as erreur:
            print(erreur)


if __name__ == "__main__":
    menu()
