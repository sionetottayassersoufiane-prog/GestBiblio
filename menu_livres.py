import livres


def afficher(fiches):
    if not fiches:
        print("Aucun livre trouvé.")
    for fiche in fiches:
        print(f"{fiche['id']}  {fiche['titre']}  ({fiche['auteur']})")


def menu():
    while True:
        print("1 Catalogue  2 Chercher  3 Ajouter  4 Modifier  5 Retirer  0 Retour")
        choix = input("Livres > ").strip()
        try:
            if choix == "0":
                return
            if choix == "1":
                afficher(livres.lister())
            elif choix == "2":
                afficher(livres.rechercher(input("Titre ou auteur > ")))
            elif choix == "3":
                afficher([livres.ajouter(input("Titre > "), input("Auteur > "))])
            elif choix in ("4", "5"):
                valeur = input("Numéro du livre > ").strip()
                if not valeur.isdecimal():
                    print("Entre un numéro de livre.")
                    continue
                numero = int(valeur)
                if choix == "4":
                    afficher([livres.modifier(numero, input("Titre > "), input("Auteur > "))])
                elif input("Confirmer le retrait avec oui > ").strip().casefold() == "oui":
                    livres.supprimer(numero)
                    print("Livre retiré.")
            else:
                print("Choisis un numéro de 0 à 5.")
        except (ValueError, OSError) as erreur:
            print(erreur)


if __name__ == "__main__":
    menu()
