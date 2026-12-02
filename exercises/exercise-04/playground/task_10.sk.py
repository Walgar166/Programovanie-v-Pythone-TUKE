import tempfile
import unittest
from pathlib import Path

from app.batch import batch_total, most_expensive
from app.parser import load_shipments
from app.report import render_report, save_report

# Súbory projektu (app/) sú v editore pripravené ako v starter ZIP.
# Pôvodné funkcie z app/ ešte obsahujú chyby; nahraďte ich svojimi opravenými verziami.

# ==================================================
# Úloha 10.1 – Integračný test
# ==================================================

# TODO: jeden test: načítanie troch riadkov, súčet dávky, najdrahšia zásielka,
#       vytvorenie a uloženie reportu


class TestIntegration(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: nahraďte vlastnými testami
        self.skipTest("zatiaľ bez testov")


# ==================================================
# Úloha 10.2 – Celá testovacia sada
# ==================================================

# TODO: spojte sem testy z úloh 2 až 9 (spolu aspoň 15) a overte opakované spustenie

# ==================================================
# SPUSTENIE TESTOV
# ==================================================

if __name__ == "__main__":
    unittest.main()
