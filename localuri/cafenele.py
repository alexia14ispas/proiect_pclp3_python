
def afiseaza_cafenele(localuri):
    cafenele = [
        local for local in localuri
        if local["categorie"] == "cafenea"
    ]

    if not cafenele:
        print("Nu exista cafenele in catalog.")
        return

    for cafenea in cafenele:
        print(
            f'{cafenea["id"]}. {cafenea["nume"]} | '
            f'Specific: {cafenea["specific"]} | '
            f'Locatie: {cafenea["locatie"]} | '
            f'Pret mediu: {cafenea["pret_mediu"]} lei | '
            f'Atmosfera: {cafenea["atmosfera"]} | '
            f'Program: {cafenea["program"]}'
        )


def cauta_cafenele(localuri, locatie=None, specific=None):
    rezultat = []

    for local in localuri:
        if local["categorie"] == "cafenea":
            if locatie and locatie.lower() not in local["locatie"].lower():
                continue

            if specific and specific.lower() not in local["specific"].lower():
                continue

            rezultat.append(local)

    return rezultat
