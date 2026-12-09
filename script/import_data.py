import csv
import sqlite3
import os


DB_PATH = os.getenv("DB_PATH", "/data/ventes.db")

CSV_MAGASINS = os.getenv(
    "CSV_MAGASINS",
    "/csv/magasins.csv"
)

CSV_PRODUITS = os.getenv(
    "CSV_PRODUITS",
    "/csv/produits.csv"
)

CSV_VENTES = os.getenv(
    "CSV_VENTES",
    "/csv/ventes.csv"
)


def import_magasin():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(
        CSV_MAGASINS,
        "r",
        encoding="utf-8-sig"
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        for row in lecteur:

            cursor.execute("""
                INSERT OR REPLACE INTO magasin
                (
                    id_magasin,
                    ville,
                    nombre_salaries
                )
                VALUES (?, ?, ?)
            """, (
                int(row["ID Magasin"]),
                row["Ville"],
                int(row["Nombre de salariés"])
            ))

    conn.commit()
    conn.close()

    print("✓ Magasins importés.")


def import_produit():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(
        CSV_PRODUITS,
        "r",
        encoding="utf-8-sig"
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        for row in lecteur:

            cursor.execute("""
                INSERT OR REPLACE INTO produit
                (
                    id_produit,
                    nom,
                    prix,
                    stock
                )
                VALUES (?, ?, ?, ?)
            """, (
                row["ID Référence produit"],
                row["Nom"],
                float(row["Prix"]),
                int(row["Stock"])
            ))

    conn.commit()
    conn.close()

    print("✓ Produits importés.")


def import_ventes():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    nouvelles_ventes = 0

    with open(
        CSV_VENTES,
        "r",
        encoding="utf-8-sig"
    ) as fichier:

        lecteur = csv.DictReader(fichier)

        for row in lecteur:

            cursor.execute("""
                INSERT OR IGNORE INTO vente
                (
                    date_vente,
                    id_produit,
                    quantite,
                    id_magasin
                )
                VALUES (?, ?, ?, ?)
            """, (
                row["Date"],
                row["ID Référence produit"],
                int(row["Quantité"]),
                int(row["ID Magasin"])
            ))

            if cursor.rowcount == 1:
                nouvelles_ventes += 1

    conn.commit()
    conn.close()

    print(
        f"✓ Ventes : {nouvelles_ventes} "
        f"nouvelle(s) vente(s) importée(s)."
    )


def import_all():

    print("\n--- Import des magasins ---")
    import_magasin()

    print("\n--- Import des produits ---")
    import_produit()

    print("\n--- Import des ventes ---")
    import_ventes()