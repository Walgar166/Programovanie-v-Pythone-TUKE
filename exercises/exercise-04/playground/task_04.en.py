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
# Task 4.1 – Boundary tests
# ==================================================

# TODO: values just below, exactly on and just above the 1, 5 and 20 kg boundaries,
#       plus express and rounding


class TestShippingPrice(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 4.2 – Fixing the boundaries
# ==================================================

# TODO: fix shipping_price() above according to the tariff in the assignment

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
