"""Point d'entrée de GestBiblio."""
from importlib import import_module

RUBRIQUES = ["Livres", "Membres", "Emprunts", "Statistiques"]
MODULES = {}


def main():
    while True:
        print("\nGESTBIBLIO")
        for numero, nom in enumerate(RUBRIQUES, 1):
            print(numero, nom)
        choix = input("0 Quitter > ").strip()
        if choix == "0":
            return
        if choix in MODULES:
            import_module(MODULES[choix]).menu()
        else:
            print("Rubrique indisponible")


if __name__ == "__main__":
    main()
