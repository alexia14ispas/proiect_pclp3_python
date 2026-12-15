
from baza_date.database import conectare


def importa_localuri(localuri):
    conexiune = conectare()
    cursor = conexiune.cursor()

    for local in localuri:
        cursor.execute("""
            INSERT OR IGNORE INTO localuri (
                id, nume, categorie, locatie,
                specific, pret_mediu, atmosfera, program
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            local["id"],
            local["nume"],
            local["categorie"],
            local["locatie"],
            local["specific"],
            local["pret_mediu"],
            local["atmosfera"],
            local["program"]
        ))

    conexiune.commit()
    conexiune.close()


def obtine_toate_localurile():
    conexiune = conectare()
    cursor = conexiune.cursor()

    cursor.execute("""
        SELECT id, nume, categorie, locatie,
               specific, pret_mediu, atmosfera, program
        FROM localuri
    """)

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
