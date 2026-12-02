import unittest

from app.models import Shipment

# ==================================================
# FUNKCIE Z PREDCHÁDZAJÚCICH ÚLOH
# ==================================================

# Ak ste túto funkciu opravili v predchádzajúcej úlohe, nahraďte ju svojou verziou.


ZONE_BASE_PRICE = {
    "SK": 2.50,
    "EU": 5.00,
}


def shipping_price(weight_kg: float, zone: str, express: bool) -> float:
    if weight_kg < 0 or weight_kg > 20:
        raise ValueError("Weight must be greater than zero and at most 20 kg.")

    price = ZONE_BASE_PRICE[zone]
    if weight_kg >= 5:
        price += 5
    elif weight_kg >= 1:
        price += 2

    if express:
        price *= 1.5

    return round(price, 2)


# ==================================================
# KÓD NA TESTOVANIE
# ==================================================

# Kópia z app/batch.py zo startera aj s úmyselnými chybami. Opravujte ju tu.


def batch_total(shipments: list[Shipment]) -> float:
    total = 0.0
    while shipments:
        shipment = shipments.pop()
        total += shipping_price(
            shipment.weight_kg,
            shipment.zone,
            shipment.express,
        )
    return round(total, 2)


# ==================================================
# Úloha 6.1 – Testy so setUp()
# ==================================================

# TODO: testy pre prázdny zoznam, jednu zásielku a kombinovanú dávku;
#       vstupné dáta pripravte v setUp()


class TestBatchTotal(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 6.2 – Funkcia nemení vstup
# ==================================================

# TODO: test, že batch_total() nemení vstupný zoznam, a oprava funkcie vyššie

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
