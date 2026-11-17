from autentificare.autentificare import (
    inregistreaza_utilizator,
    autentifica_utilizator
)

utilizatori = {}

# Inregistrare
inregistreaza_utilizator("ana123", "parola123", utilizatori)

# Autentificare corecta
rezultat = autentifica_utilizator(
    "ana123", "parola123", utilizatori
)
print("Autentificare:", rezultat is not None)

# Parola gresita
rezultat = autentifica_utilizator(
    "ana123", "gresit123", utilizatori
)
print("Parola gresita:", rezultat is None)