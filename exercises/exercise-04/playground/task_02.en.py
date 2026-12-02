import unittest

from app.models import Shipment

# ==================================================
# CODE UNDER TEST
# ==================================================

# Copy of app/parser.py from the starter, including the intentional defects. Fix it here.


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
# Task 2.1 – Failing test
# ==================================================

# TODO: a test in a unittest.TestCase subclass that captures the bug from Task 1;
#       first confirm that it fails


class TestParseShipment(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 2.2 – Smallest fix
# ==================================================

# TODO: make the smallest fix in parse_shipment() above and run the test again

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
