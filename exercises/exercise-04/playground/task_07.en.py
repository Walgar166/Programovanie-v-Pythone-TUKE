import unittest

from app.models import Shipment

# ==================================================
# FUNCTIONS FROM PREVIOUS TASKS
# ==================================================

# If you fixed this function in a previous task, replace it with your version.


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
# CODE UNDER TEST
# ==================================================

# Copy of app/batch.py from the starter, including the intentional defects. Fix it here.


def most_expensive(shipments: list[Shipment]) -> Shipment | None:
    return max(
        shipments,
        key=lambda shipment: shipping_price(
            shipment.weight_kg,
            shipment.zone,
            shipment.express,
        ),
    )


# ==================================================
# Task 7.1 – Empty-input regression test
# ==================================================

# TODO: first a test for empty input; confirm that the original version fails


class TestMostExpensive(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 7.2 – More tests and the fix
# ==================================================

# TODO: tests for the highest price, a tie and an unchanged input; fix the function above

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
