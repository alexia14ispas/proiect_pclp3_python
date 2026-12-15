
from baza_date.database import creeaza_tabele
from baza_date.localuri_db import importa_localuri, obtine_toate_localurile
from localuri.date_localuri import localuri


if __name__ == "__main__":
    creeaza_tabele()

    importa_localuri(localuri)

    localuri_db = obtine_toate_localurile()

    print("Localuri salvate in baza de date:")
    for local in localuri_db:
        print(local["nume"])

    print("Numar localuri:", len(localuri_db))
