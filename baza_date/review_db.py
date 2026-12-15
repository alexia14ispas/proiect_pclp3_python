
from baza_date.database import conectare


def adauga_review_db(username, id_local, nota, comentariu):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        INSERT INTO reviewuri (
            username, id_local, nota, comentariu
        )
        VALUES (?, ?, ?, ?)
    """, (username, id_local, nota, comentariu))

    conexiune.commit()
    conexiune.close()


def obtine_reviewuri_db(id_local):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        SELECT username, nota, comentariu, data
        FROM reviewuri
        WHERE id_local = ?
        ORDER BY id DESC
    """, (id_local,))

    rezultate = cursor.fetchall()
    conexiune.close()

    reviewuri = []

    for rezultat in rezultate:
        review = {
            "username": rezultat[0],
            "nota": rezultat[1],
            "comentariu": rezultat[2],
            "data": rezultat[3]
        }

        reviewuri.append(review)

    return reviewuri


def calculeaza_rating_db(id_local):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        SELECT AVG(nota)
        FROM reviewuri
        WHERE id_local = ?
    """, (id_local,))

    rezultat = cursor.fetchone()[0]
    conexiune.close()

    if rezultat is None:
        return None

    return round(rezultat, 2)
