import stats


def menu():
    while True:
        try:
            print("Livres les plus empruntés")
            for livre in stats.livres_populaires():
                print(livre["id"], livre["titre"], livre["prets"])
            print("Membres les plus actifs")
            for membre in stats.membres_actifs():
                print(membre["id"], membre["nom"], membre["prets"])
            print(f"Occupation du catalogue : {stats.taux_occupation():g} %")
        except (OSError, ValueError) as erreur:
            print(str(erreur))
        choix = input("1 Actualiser  0 Retour > ").strip()
        if choix == "0":
            return
        if choix != "1":
            print("Choisis 1 ou 0.")


if __name__ == "__main__":
    menu()
