def valideaza_username(username):
    username = username.strip()

    if not username:
        raise ValueError("Username-ul nu poate fi gol.")

    if len(username) < 3:
        raise ValueError("Username-ul trebuie sa aiba minimum 3 caractere.")

    if " " in username:
        raise ValueError("Username-ul nu poate contine spatii.")

    return username


def valideaza_parola(parola):
    if not parola:
        raise ValueError("Parola nu poate fi goala.")

    if len(parola) < 6:
        raise ValueError("Parola trebuie sa aiba minimum 6 caractere.")

    return True