
def creeaza_review(id_review, username, id_local, nota, comentariu):
    if not isinstance(nota, int) or isinstance(nota, bool):
        raise ValueError("Nota trebuie sa fie un numar intreg.")

    if nota < 1 or nota > 5:
        raise ValueError("Nota trebuie sa fie intre 1 si 5.")

    comentariu = comentariu.strip()

    if not comentariu:
        raise ValueError("Comentariul nu poate fi gol.")

    if not username.strip():
        raise ValueError("Username-ul nu poate fi gol.")

    return {
        "id": id_review,
        "username": username,
        "id_local": id_local,
        "nota": nota,
        "comentariu": comentariu
    }


def adauga_review(reviewuri, review, localuri):
    exista = False

    for local in localuri:
        if local["id"] == review["id_local"]:
            exista = True
            break

    if not exista:
        raise ValueError("Localul nu exista in catalog.")

    reviewuri.append(review)


def calculeaza_rating_mediu(reviewuri, id_local):
    note = []

    for review in reviewuri:
        if review["id_local"] == id_local:
            note.append(review["nota"])

    if len(note) == 0:
        return None

    return round(sum(note) / len(note), 2)


def afiseaza_reviewuri(reviewuri, id_local):
    gasite = False

    for review in reviewuri:
        if review["id_local"] == id_local:
            gasite = True
            print(
                f'{review["username"]}: '
                f'{review["nota"]}/5 - {review["comentariu"]}'
            )

    if not gasite:
        print("Acest local nu are review-uri.")

    rating = calculeaza_rating_mediu(reviewuri, id_local)

    if rating is None:
        print("Rating: Fara review-uri")
    else:
        print("Rating mediu:", rating)
