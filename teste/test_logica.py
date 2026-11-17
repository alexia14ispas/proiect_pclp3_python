
import unittest

from localuri.date_localuri import localuri
from localuri.restaurante import cauta_restaurante
from localuri.cafenele import cauta_cafenele
from localuri.review_uri import (
    creeaza_review,
    adauga_review,
    calculeaza_rating_mediu
)


class TestLocaluri(unittest.TestCase):

    def test_exista_localuri(self):
        self.assertGreater(len(localuri), 0)

    def test_cauta_restaurante(self):
        rezultat = cauta_restaurante(localuri)
        self.assertEqual(len(rezultat), 4)

    def test_cauta_cafenele(self):
        rezultat = cauta_cafenele(localuri)
        self.assertEqual(len(rezultat), 4)

    def test_creare_review(self):
        review = creeaza_review(
            1, "ana", 1, 5, "Foarte bun!"
        )
        self.assertEqual(review["nota"], 5)

    def test_nota_invalida(self):
        with self.assertRaises(ValueError):
            creeaza_review(1, "ana", 1, 8, "Bun")

    def test_comentariu_gol(self):
        with self.assertRaises(ValueError):
            creeaza_review(1, "ana", 1, 5, " ")

    def test_adaugare_review(self):
        reviewuri = []
        review = creeaza_review(1, "ana", 1, 5, "Excelent!")
        adauga_review(reviewuri, review, localuri)

        self.assertEqual(len(reviewuri), 1)

    def test_rating_mediu(self):
        reviewuri = [
            {"id": 1, "username": "ana", "id_local": 1,
             "nota": 5, "comentariu": "Excelent"},
            {"id": 2, "username": "ion", "id_local": 1,
             "nota": 3, "comentariu": "Bun"}
        ]

        rating = calculeaza_rating_mediu(reviewuri, 1)

        self.assertEqual(rating, 4)

    def test_fara_reviewuri(self):
        self.assertIsNone(calculeaza_rating_mediu([], 1))


if __name__ == "__main__":
    unittest.main()
