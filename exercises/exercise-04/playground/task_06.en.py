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
# Task 6.1 – Tests with setUp()
# ==================================================

# TODO: tests for an empty list, one parcel and a mixed batch;
#       prepare the input data in setUp()


class TestBatchTotal(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 6.2 – The function keeps its input
# ==================================================

# TODO: a test that batch_total() does not change the input list, and a fix above

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
