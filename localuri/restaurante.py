
def afiseaza_restaurante(localuri):
    restaurante = [
        local for local in localuri
        if local["categorie"] == "restaurant"
    ]

    if not restaurante:
        print("Nu exista restaurante in catalog.")
        return

    for restaurant in restaurante:
        print(
            f'{restaurant["id"]}. {restaurant["nume"]} | '
            f'Specific: {restaurant["specific"]} | '
            f'Locatie: {restaurant["locatie"]} | '
            f'Pret mediu: {restaurant["pret_mediu"]} lei | '
            f'Atmosfera: {restaurant["atmosfera"]} | '
            f'Program: {restaurant["program"]}'
        )


def cauta_restaurante(localuri, locatie=None, specific=None):
    rezultat = []

    for local in localuri:
        if local["categorie"] == "restaurant":
            if locatie and locatie.lower() not in local["locatie"].lower():
                continue

            if specific and specific.lower() not in local["specific"].lower():
                continue

            rezultat.append(local)

    return rezultat
