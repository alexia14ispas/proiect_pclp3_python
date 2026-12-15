from baza_date.database import conectare


def adauga_utilizator_db(username, sare, parola_hash):
    conexiune = conectare()
    cursor = conexiune.cursor()

    try:
        cursor.execute("""
            INSERT INTO utilizatori (username, sare, parola_hash)
            VALUES (?, ?, ?)
        """, (username, sare, parola_hash))

        conexiune.commit()

    except Exception:
        conexiune.rollback()
        raise

    finally:
        conexiune.close()


def obtine_utilizator_db(username):
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        SELECT username, sare, parola_hash
        FROM utilizatori
        WHERE username = ?
    """, (username.lower(),))

    utilizator = cursor.fetchone()
    conexiune.close()

    if utilizator is None:
        return None

    return {
        "username": utilizator[0],
        "sare": utilizator[1],
        "parola_hash": utilizator[2]
    }