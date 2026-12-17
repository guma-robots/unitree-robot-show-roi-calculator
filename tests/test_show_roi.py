"""Unit tests for unitree_show_roi (zero external dependencies)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from unitree_show_roi.calculator import calculate_show_roi  # noqa: E402
from unitree_show_roi.cli import main as cli_main  # noqa: E402
from unitree_show_roi.models import FLEET_MODELS, REGION_BASELINES  # noqa: E402


class TestUnitreeShowRoi(unittest.TestCase):
    def test_models_and_regions_present(self) -> None:
        for m in ("go2-edu", "r1", "g1-basic", "g1-edu"):
            self.assertIn(m, FLEET_MODELS)
        for r in ("CN", "US", "EU", "AE"):
            self.assertIn(r, REGION_BASELINES)

    def test_cn_dual_g1_edu_used_beats_new_payback(self) -> None:
        res = calculate_show_roi("g1-edu", region="CN", units=2, show_fee_total=18000, events_per_year=24)
        self.assertEqual(res.status, "PROFITABLE")
        self.assertEqual(res.capex_new, 498000.0)
        self.assertEqual(res.capex_used, 344000.0)
        self.assertEqual(res.capex_savings, 154000.0)
        self.assertLess(res.payback_shows_used, res.payback_shows_new)
        self.assertGreater(res.payback_acceleration_shows, 0)

    def test_us_and_ae_regional_currency_estimation(self) -> None:
        us = calculate_show_roi("g1-basic", region="US", units=3)
        ae = calculate_show_roi("go2-edu", region="AE", units=2)
        self.assertEqual(us.currency, "USD")
        self.assertEqual(ae.currency, "USD")
        self.assertGreater(us.annual_roi_used_pct, us.annual_roi_new_pct)

    def test_unprofitable_show_returns_nonzero_cli(self) -> None:
        res = calculate_show_roi("r1", region="CN", units=1, show_fee_total=500, crew_logistics_cost=2000)
        self.assertEqual(res.status, "UNPROFITABLE")
        self.assertIsNone(res.payback_shows_used)
        rc = cli_main(["estimate", "--model", "r1", "--region", "CN", "--units", "1", "--show-fee", "500", "--crew-cost", "2000"])
        self.assertEqual(rc, 1)

    def test_rehearsal_hours_scale_with_fleet_size(self) -> None:
        one = calculate_show_roi("g1-edu", units=1)
        four = calculate_show_roi("g1-edu", units=4)
        self.assertGreater(four.choreography_rehearsal_hours, one.choreography_rehearsal_hours)

    def test_invalid_model_raises(self) -> None:
        with self.assertRaises(ValueError):
            calculate_show_roi("invalid-bot")

    def test_invalid_region_raises(self) -> None:
        with self.assertRaises(ValueError):
            calculate_show_roi("g1-edu", region="XX")

    def test_cli_list_and_estimate_exit_zero(self) -> None:
        self.assertEqual(cli_main(["list", "--format", "json"]), 0)
        self.assertEqual(cli_main(["estimate", "--model", "g1-edu", "--region", "AE", "--units", "2", "--format", "json"]), 0)


if __name__ == "__main__":
    unittest.main()
