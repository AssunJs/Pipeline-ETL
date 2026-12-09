from init_db import create_database
from import_data import import_all
from analysis import run_analysis


def main():

    print("========================================")
    print("     PROJET DATA ENGINEERING")
    print("========================================")

    print("\n[1] Création de la base de données")
    create_database()

    print("\n[2] Import des données")
    import_all()

    print("\n[3] Analyse SQL")
    run_analysis()

    print("\n========================================")
    print("     TRAITEMENT TERMINE")
    print("========================================")


if __name__ == "__main__":
    main()