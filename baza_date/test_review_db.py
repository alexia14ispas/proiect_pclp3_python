
from baza_date.database import creeaza_tabele
from baza_date.review_db import (
    adauga_review_db,
    obtine_reviewuri_db,
    calculeaza_rating_db
)

if __name__ == "__main__":
    creeaza_tabele()

    adauga_review_db(
        "alexia",
        1,
        5,
        "Mancare foarte buna si atmosfera placuta!"
    )

    adauga_review_db(
        "maria",
        1,
        4,
        "Servire buna, dar putin aglomerat."
    )

    reviewuri = obtine_reviewuri_db(1)

    print("Review-uri pentru localul cu ID 1:")

    for review in reviewuri:
        print(review)

    rating = calculeaza_rating_db(1)

    print("Rating mediu:", rating)
