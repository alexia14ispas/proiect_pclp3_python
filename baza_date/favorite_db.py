
from baza_date.database import conectare


def adauga_favorit(username, id_local):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO favorite (username, id_local)
        VALUES (?, ?)
    """, (username, id_local))

    conexiune.commit()
    conexiune.close()


def sterge_favorit(username, id_local):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        DELETE FROM favorite
        WHERE username = ? AND id_local = ?
    """, (username, id_local))

    conexiune.commit()
    conexiune.close()


def obtine_favorite(username):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        SELECT localuri.id, localuri.nume, localuri.categorie,
               localuri.locatie, localuri.specific,
               localuri.pret_mediu, localuri.atmosfera,
               localuri.program
        FROM favorite
        JOIN localuri ON favorite.id_local = localuri.id
        WHERE favorite.username = ?
    """, (username,))

    rezultate = cursor.fetchall()
    conexiune.close()

    localuri = []

    for rezultat in rezultate:
        local = {
            "id": rezultat[0],
            "nume": rezultat[1],
            "categorie": rezultat[2],
            "locatie": rezultat[3],
            "specific": rezultat[4],
            "pret_mediu": rezultat[5],
            "atmosfera": rezultat[6],
            "program": rezultat[7]
        }

        localuri.append(local)

    return localuri
