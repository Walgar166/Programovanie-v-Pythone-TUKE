import unittest

# ==================================================
# CODE UNDER TEST
# ==================================================

# Copy of app/shipping.py from the starter, including the intentional defects. Fix it here.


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
# Task 5.1 – Exception tests
# ==================================================

# TODO: tests for weight 0, negative, above 20 kg and an unknown zone (assertRaises)


class TestShippingPriceErrors(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 5.2 – ValueError for the whole contract
# ==================================================

# TODO: change shipping_price() above so every violation raises ValueError

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
