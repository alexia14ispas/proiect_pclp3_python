
import sqlite3


import os

NUME_BAZA_DATE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "restaurant_finder.db"
)


def conectare():
    conexiune = sqlite3.connect(NUME_BAZA_DATE)
    conexiune.execute("PRAGMA foreign_keys = ON")
    return conexiune
    print("Baza de date folosita:", NUME_BAZA_DATE)

def creeaza_tabele():
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS localuri (
            id INTEGER PRIMARY KEY,
            nume TEXT NOT NULL,
            categorie TEXT NOT NULL,
            locatie TEXT NOT NULL,
            specific TEXT,
            pret_mediu REAL,
            atmosfera TEXT,
            program TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviewuri (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            id_local INTEGER NOT NULL,
            nota INTEGER NOT NULL CHECK(nota BETWEEN 1 AND 5),
            comentariu TEXT NOT NULL,
            data TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_local) REFERENCES localuri(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS favorite (
            username TEXT NOT NULL,
            id_local INTEGER NOT NULL,
            PRIMARY KEY (username, id_local),
            FOREIGN KEY (id_local) REFERENCES localuri(id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS utilizatori (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            sare TEXT NOT NULL,
            parola_hash TEXT NOT NULL
        )
    """)
    conexiune.commit()
    conexiune.close()
