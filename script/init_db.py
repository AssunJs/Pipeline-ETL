import sqlite3
import os


DB_PATH = os.getenv("DB_PATH", "/data/ventes.db")


def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    # Activation des clés étrangères
    cursor.execute("PRAGMA foreign_keys = ON")

    cursor.executescript("""

        CREATE TABLE IF NOT EXISTS magasin (
            id_magasin INTEGER PRIMARY KEY,
            ville TEXT NOT NULL,
            nombre_salaries INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS produit (
            id_produit TEXT PRIMARY KEY,
            nom TEXT NOT NULL,
            prix REAL NOT NULL,
            stock INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS vente (
            id_vente INTEGER PRIMARY KEY AUTOINCREMENT,
            date_vente TEXT NOT NULL,
            id_produit TEXT NOT NULL,
            quantite INTEGER NOT NULL,
            id_magasin INTEGER NOT NULL,

            FOREIGN KEY (id_produit)
                REFERENCES produit(id_produit),

            FOREIGN KEY (id_magasin)
                REFERENCES magasin(id_magasin),

            UNIQUE (
                date_vente,
                id_produit,
                id_magasin
            )
        );

        CREATE TABLE IF NOT EXISTS analyse (
            id_analyse INTEGER PRIMARY KEY AUTOINCREMENT,
            type_analyse TEXT NOT NULL,
            date_analyse TEXT NOT NULL,
            resultat TEXT NOT NULL
        );

    """)

    conn.commit()
    conn.close()

    print("Base de données créée avec succès.")
    print("Tables : magasin, produit, vente, analyse")