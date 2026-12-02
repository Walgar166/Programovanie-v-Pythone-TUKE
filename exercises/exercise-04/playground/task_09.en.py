import tempfile
import unittest
from pathlib import Path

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
# CODE UNDER TEST
# ==================================================

# Copy of app/report.py from the starter, including the intentional defects. Fix it here.


def render_report(shipments: list[Shipment]) -> str:
    expensive = most_expensive(shipments)
    return (
        f"Shipments: {len(shipments)}\n"
        f"Total price: {batch_total(shipments):.2f} EUR\n"
        f"Most expensive: {expensive.reference}\n"
    )


def save_report(path: Path, content: str) -> None:
    path.write_text(content)


# ==================================================
# Task 9.1 – Report content test
# ==================================================

# TODO: tests of render_report() for a normal and an empty batch


class TestReport(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 9.2 – Saving into a temporary directory
# ==================================================

# TODO: a save_report() test with tempfile.TemporaryDirectory into a missing subdirectory;
#       check existence and exact UTF-8 contents; fix the functions above

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
