import hashlib
import secrets

from .validare import valideaza_username, valideaza_parola
from baza_date.utilizatori_db import (
    adauga_utilizator_db,
    obtine_utilizator_db
)


def inregistreaza_utilizator(username, parola):
    username = valideaza_username(username)
    valideaza_parola(parola)

    if obtine_utilizator_db(username.lower()) is not None:
        raise ValueError("Acest username exista deja.")

    sare = secrets.token_hex(16)

    parola_hash = hashlib.pbkdf2_hmac(
        "sha256",
        parola.encode("utf-8"),
        sare.encode("utf-8"),
        200000
    ).hex()

    adauga_utilizator_db(username.lower(), sare, parola_hash)

    return {
        "username": username,
        "sare": sare,
        "parola_hash": parola_hash
    }


def autentifica_utilizator(username, parola):
    username = username.strip()

    utilizator = obtine_utilizator_db(username.lower())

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

    return None