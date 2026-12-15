
from rapidfuzz import process, fuzz


def cauta_fuzzy(text, localuri, prag=60):
    if not text.strip():
        return localuri

    nume_localuri = [local["nume"] for local in localuri]

    rezultate = process.extract(
        text,
        nume_localuri,
        scorer=fuzz.WRatio,
        limit=None,
        score_cutoff=prag
    )

    localuri_gasite = []

    for rezultat in rezultate:
        nume_gasit = rezultat[0]

        for local in localuri:
            if local["nume"] == nume_gasit:
                localuri_gasite.append(local)
                break

    return localuri_gasite
