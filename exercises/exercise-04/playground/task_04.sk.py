import unittest

# ==================================================
# KÓD NA TESTOVANIE
# ==================================================

# Kópia z app/shipping.py zo startera aj s úmyselnými chybami. Opravujte ju tu.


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
# Úloha 4.1 – Testy hraníc
# ==================================================

# TODO: hodnoty tesne pod, presne na a tesne nad hranicami 1, 5 a 20 kg,
#       aj express a zaokrúhlenie


class TestShippingPrice(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 4.2 – Oprava hraníc
# ==================================================

# TODO: opravte shipping_price() vyššie podľa cenníka v zadaní

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
