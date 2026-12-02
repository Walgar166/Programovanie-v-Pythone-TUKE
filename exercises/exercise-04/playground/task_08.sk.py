import unittest
from collections.abc import Iterable

from app.models import Shipment

# ==================================================
# VSTUPNÉ DÁTA
# ==================================================

LINES = [
    "PK-001;SK;2.5;no",
    "",
    "   ",
    "PK-002;EU;0.8;yes",
]

# ==================================================
# FUNKCIE Z PREDCHÁDZAJÚCICH ÚLOH
# ==================================================

# Ak ste túto funkciu opravili v predchádzajúcej úlohe, nahraďte ju svojou verziou.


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
# KÓD NA TESTOVANIE
# ==================================================

# Kópia z app/parser.py zo startera aj s úmyselnými chybami. Opravujte ju tu.


def load_shipments(lines: Iterable[str]) -> list[Shipment]:
    return [parse_shipment(line) for line in lines if line]


# ==================================================
# Úloha 8.1 – Pozorovanie cez breakpoint()
# ==================================================

# TODO: prepíšte load_shipments() na cyklus, pred volanie parsera pridajte breakpoint()
#       a zavolajte load_shipments(LINES)

# ==================================================
# Úloha 8.2 – Pozorovaná hodnota a príčina
# ==================================================

# TODO: zapíšte, ktorý riadok sa poslal do parsera a prečo
#
# Pozorovaná hodnota:
# Príčina:

# ==================================================
# Úloha 8.3 – Regresný test a oprava
# ==================================================

# TODO: regresný test a oprava load_shipments() vyššie


class TestLoadShipments(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
