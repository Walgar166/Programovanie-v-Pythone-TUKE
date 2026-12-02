import unittest
from collections.abc import Iterable

from app.models import Shipment

# ==================================================
# INPUT DATA
# ==================================================

LINES = [
    "PK-001;SK;2.5;no",
    "",
    "   ",
    "PK-002;EU;0.8;yes",
]

# ==================================================
# FUNCTIONS FROM PREVIOUS TASKS
# ==================================================

# If you fixed this function in a previous task, replace it with your version.


def parse_shipment(line: str) -> Shipment:
    fields = line.split(";")
    if len(fields) != 4:
        raise ValueError("A shipment line must contain four fields.")

    reference, zone, weight_text, express_text = fields
    if not reference:
        raise ValueError("Shipment reference cannot be empty.")

    return Shipment(
        reference=reference,
        zone=zone,
        weight_kg=float(weight_text),
        express=bool(express_text),
    )


# ==================================================
# CODE UNDER TEST
# ==================================================

# Copy of app/parser.py from the starter, including the intentional defects. Fix it here.


def load_shipments(lines: Iterable[str]) -> list[Shipment]:
    return [parse_shipment(line) for line in lines if line]


# ==================================================
# Task 8.1 – Observing with breakpoint()
# ==================================================

# TODO: rewrite load_shipments() as a loop, add breakpoint() before the parser call
#       and call load_shipments(LINES)

# ==================================================
# Task 8.2 – Observed value and cause
# ==================================================

# TODO: write down which line reached the parser and why
#
# Observed value:
# Cause:

# ==================================================
# Task 8.3 – Regression test and fix
# ==================================================

# TODO: a regression test and a fix of load_shipments() above


class TestLoadShipments(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
