import unittest

from app.models import Shipment

# ==================================================
# KÓD NA TESTOVANIE
# ==================================================

# Kópia z app/parser.py zo startera aj s úmyselnými chybami. Opravujte ju tu.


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
# Úloha 2.1 – Zlyhávajúci test
# ==================================================

# TODO: test v triede odvodenej od unittest.TestCase, ktorý zachytí chybu z úlohy 1;
#       najprv overte, že zlyhá


class TestParseShipment(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 2.2 – Najmenšia oprava
# ==================================================

# TODO: urobte najmenšiu opravu v parse_shipment() vyššie a spustite test znova

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
