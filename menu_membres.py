import membres


def menu():
    while True:
        print("1 Liste  2 Inscrire  3 Modifier  4 Désinscrire  0 Retour")
        choix = input("Membres > ").strip()
        try:
            if choix == "0":
                return
            if choix == "1":
                fiches = membres.lister()
                if not fiches:
                    print("Aucun membre inscrit.")
                for fiche in fiches:
                    print(fiche["id"], fiche["nom"])
            elif choix == "2":
                fiche = membres.inscrire(input("Nom > "))
                print("Membre inscrit sous le numéro", fiche["id"])
            elif choix in ("3", "4"):
                valeur = input("Numéro du membre > ").strip()
                if not valeur.isdecimal():
                    print("Entre un numéro de membre.")
                    continue
                numero = int(valeur)
                if choix == "3":
                    fiche = membres.modifier(numero, input("Nouveau nom > "))
                    print("Fiche modifiée", fiche["nom"])
                elif input("Confirmer la désinscription avec oui > ").strip().casefold() == "oui":
                    membres.desinscrire(numero)
                    print("Désinscription enregistrée.")
            else:
                print("Choisis un numéro de 0 à 4.")
        except (OSError, ValueError) as erreur:
            print(erreur)


if __name__ == "__main__":
    menu()
