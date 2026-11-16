import hashlib
import secrets

from .validare import valideaza_username, valideaza_parola


def inregistreaza_utilizator(username, parola, utilizatori):
    username = valideaza_username(username)
    valideaza_parola(parola)

    cheie = username.lower()

    if cheie in utilizatori:
        raise ValueError("Acest username exista deja.")

    sare = secrets.token_hex(16)

    parola_hash = hashlib.pbkdf2_hmac(
        "sha256",
        parola.encode("utf-8"),
        sare.encode("utf-8"),
        200000
    ).hex()

    utilizator = {
        "username": username,
        "sare": sare,
        "parola_hash": parola_hash
    }

    utilizatori[cheie] = utilizator

    return utilizator


def autentifica_utilizator(username, parola, utilizatori):
    username = username.strip()
    cheie = username.lower()

    utilizator = utilizatori.get(cheie)

    if utilizator is None:
        return None

    parola_hash = hashlib.pbkdf2_hmac(
        "sha256",
        parola.encode("utf-8"),
        utilizator["sare"].encode("utf-8"),
        200000
    ).hex()

    if secrets.compare_digest(
        parola_hash,
        utilizator["parola_hash"]
    ):
        return utilizator
