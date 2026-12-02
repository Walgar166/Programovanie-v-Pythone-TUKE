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
# Úloha 5.1 – Testy výnimiek
# ==================================================

# TODO: testy pre hmotnosť 0, zápornú, nad 20 kg a neznámu zónu (assertRaises)


class TestShippingPriceErrors(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 5.2 – ValueError pre celý kontrakt
# ==================================================

# TODO: upravte shipping_price() vyššie, aby všetky porušenia vyvolali ValueError

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
