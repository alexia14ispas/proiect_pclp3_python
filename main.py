
from localuri.date_localuri import localuri

from localuri.restaurante import (
    afiseaza_restaurante,
    cauta_restaurante
)

from localuri.cafenele import (
    afiseaza_cafenele,
    cauta_cafenele
)

from localuri.review_uri import (
    creeaza_review,
    adauga_review,
    afiseaza_reviewuri
)


def afiseaza_toate_localurile():
    for local in localuri:
        print(
            f'{local["id"]}. {local["nume"]} | '
            f'{local["categorie"]} | '
            f'{local["locatie"]} | '
            f'{local["specific"]} | '
            f'{local["pret_mediu"]} lei'
        )


def main():
    reviewuri = []

    while True:
        print("\n===== RESTAURANT & CAFE FINDER =====")
        print("1. Toate localurile")
        print("2. Restaurante")
        print("3. Cafenele")
        print("4. Cauta restaurant")
        print("5. Cauta cafenea")
        print("6. Adauga review")
        print("7. Vezi review-uri")
        print("0. Iesire")

        alegere = input("Alege o optiune: ")

        try:
            if alegere == "1":
                afiseaza_toate_localurile()

            elif alegere == "2":
                afiseaza_restaurante(localuri)

            elif alegere == "3":
                afiseaza_cafenele(localuri)

            elif alegere == "4":
                locatie = input("Locatie: ")
                specific = input("Specific culinar: ")

                rezultat = cauta_restaurante(
                    localuri,
                    locatie or None,
                    specific or None
                )

                afiseaza_restaurante(rezultat)

            elif alegere == "5":
                locatie = input("Locatie: ")
                specific = input("Specific: ")

                rezultat = cauta_cafenele(
                    localuri,
                    locatie or None,
                    specific or None
                )

                afiseaza_cafenele(rezultat)

            elif alegere == "6":
                afiseaza_toate_localurile()

                id_local = int(input("ID local: "))
                nota = int(input("Nota (1-5): "))
                comentariu = input("Comentariu: ")

                review = creeaza_review(
                    len(reviewuri) + 1,
                    "utilizator",
                    id_local,
                    nota,
                    comentariu
                )

                adauga_review(reviewuri, review, localuri)

                print("Review adaugat cu succes!")

            elif alegere == "7":
                id_local = int(input("ID local: "))
                afiseaza_reviewuri(reviewuri, id_local)

            elif alegere == "0":
                print("La revedere!")
                break

            else:
                print("Optiune invalida.")

        except ValueError as eroare:
            print("Eroare:", eroare)


if __name__ == "__main__":
    main()
