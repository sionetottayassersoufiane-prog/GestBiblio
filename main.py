"""Point d'entrée de GestBiblio."""
from importlib import import_module

RUBRIQUES = ["Livres", "Membres", "Emprunts", "Statistiques"]
MODULES = {"1": "menu_livres", "2": "menu_membres", "3": "menu_prets", "4": "menu_stats"}


def main():
    while True:
        print("\nGESTBIBLIO")
        for numero, nom in enumerate(RUBRIQUES, 1):
            print(numero, nom)
        choix = input("0 Quitter > ").strip()
        if choix == "0":
            return
        if choix not in {str(i) for i in range(1, len(RUBRIQUES) + 1)}:
            print("Choisis un numéro de 0 à 4.")
            continue
        if choix in MODULES:
            try:
                module = import_module(MODULES[choix])
            except ModuleNotFoundError as erreur:
                if erreur.name != MODULES[choix]:
                    raise
                print("Rubrique indisponible")
                continue
            module.menu()
        else:
            print("Rubrique indisponible")


def demarrer():
    try:
        from stockage import charger
    except ModuleNotFoundError as erreur:
        if erreur.name != "stockage":
            raise
        print("Le module de stockage manque. Vérifie l’installation de GestBiblio.")
        return 1

    for collection in ("livres", "membres", "emprunts"):
        try:
            charger(collection)
        except (OSError, ValueError) as erreur:
            print(f"Lecture impossible pour {collection} : {erreur}")
            return 1
    main()
    return 0


if __name__ == "__main__":
    raise SystemExit(demarrer())
