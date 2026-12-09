import sqlite3
import os
from datetime import datetime


DB_PATH = os.getenv("DB_PATH", "/data/ventes.db")


def save_analysis(type_analyse, resultat):

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        INSERT INTO analyse
        (
            type_analyse,
            date_analyse,
            resultat
        )
        VALUES (?, ?, ?)
    """, (
        type_analyse,
        datetime.now().isoformat(),
        resultat
    ))

    conn.commit()
    conn.close()


def run_analysis():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    # ==========================================
    # 1. CHIFFRE D'AFFAIRES TOTAL
    # ==========================================

    cursor.execute("""
        SELECT
            ROUND(
                SUM(v.quantite * p.prix),
                2
            )
        FROM vente v
        JOIN produit p
            ON v.id_produit = p.id_produit
    """)

    ca_total = cursor.fetchone()[0]

    print("\n================================")
    print("1. CHIFFRE D'AFFAIRES TOTAL")
    print("================================")

    print(f"CA total : {ca_total:.2f} €")

    save_analysis(
        "chiffre_affaires_total",
        f"{ca_total:.2f} euros"
    )


    # ==========================================
    # 2. VENTES PAR PRODUIT
    # ==========================================

    cursor.execute("""
        SELECT
            p.id_produit,
            p.nom,
            SUM(v.quantite),
            ROUND(
                SUM(v.quantite * p.prix),
                2
            )
        FROM vente v
        JOIN produit p
            ON v.id_produit = p.id_produit
        GROUP BY
            p.id_produit,
            p.nom
        ORDER BY
            SUM(v.quantite * p.prix) DESC
    """)

    produits = cursor.fetchall()

    print("\n================================")
    print("2. VENTES PAR PRODUIT")
    print("================================")

    for produit in produits:

        id_produit = produit[0]
        nom = produit[1]
        quantite = produit[2]
        chiffre_affaires = produit[3]

        print(
            f"{id_produit} - {nom} : "
            f"{quantite} unités - "
            f"{chiffre_affaires:.2f} €"
        )

        save_analysis(
            "ventes_par_produit",
            (
                f"{id_produit} - {nom} : "
                f"{quantite} unités - "
                f"{chiffre_affaires:.2f} euros"
            )
        )


    # ==========================================
    # 3. VENTES PAR VILLE
    # ==========================================

    cursor.execute("""
        SELECT
            m.ville,
            SUM(v.quantite),
            ROUND(
                SUM(v.quantite * p.prix),
                2
            )
        FROM vente v

        JOIN produit p
            ON v.id_produit = p.id_produit

        JOIN magasin m
            ON v.id_magasin = m.id_magasin

        GROUP BY
            m.ville

        ORDER BY
            SUM(v.quantite * p.prix) DESC
    """)

    villes = cursor.fetchall()

    print("\n================================")
    print("3. VENTES PAR VILLE")
    print("================================")

    for ville in villes:

        nom_ville = ville[0]
        quantite = ville[1]
        chiffre_affaires = ville[2]

        print(
            f"{nom_ville} : "
            f"{quantite} unités - "
            f"{chiffre_affaires:.2f} €"
        )

        save_analysis(
            "ventes_par_ville",
            (
                f"{nom_ville} : "
                f"{quantite} unités - "
                f"{chiffre_affaires:.2f} euros"
            )
        )

    conn.close()