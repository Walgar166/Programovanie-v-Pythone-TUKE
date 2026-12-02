import tempfile
import unittest
from pathlib import Path

from app.batch import batch_total, most_expensive
from app.parser import load_shipments
from app.report import render_report, save_report

# The project files (app/) are available in the editor as in the starter ZIP.
# The original functions in app/ still contain the defects; replace them with your fixed versions.

# ==================================================
# Task 10.1 – Integration test
# ==================================================

# TODO: one test: load three lines, batch total, most expensive parcel,
#       render and save the report


class TestIntegration(unittest.TestCase):
    def test_todo(self) -> None:
        # TODO: replace with your own tests
        self.skipTest("no tests yet")


# ==================================================
# Task 10.2 – The whole test suite
# ==================================================

# TODO: bring the tests from Tasks 2 to 9 here (at least 15 in total) and rerun the suite

# ==================================================
# RUNNING THE TESTS
# ==================================================

if __name__ == "__main__":
    unittest.main()
