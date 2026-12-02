import tempfile
import unittest
from pathlib import Path

from app.models import Shipment

# ==================================================
# FUNKCIE Z PREDCHÁDZAJÚCICH ÚLOH
# ==================================================

# Ak ste túto funkciu opravili v predchádzajúcej úlohe, nahraďte ju svojou verziou.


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
# KÓD NA TESTOVANIE
# ==================================================

# Kópia z app/report.py zo startera aj s úmyselnými chybami. Opravujte ju tu.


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
# Úloha 9.1 – Test obsahu reportu
# ==================================================

# TODO: testy render_report() pre bežnú a prázdnu dávku


class TestReport(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 9.2 – Uloženie do dočasného adresára
# ==================================================

# TODO: test save_report() cez tempfile.TemporaryDirectory do neexistujúceho podadresára;
#       overte existenciu aj presný UTF-8 obsah; opravte funkcie vyššie

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
