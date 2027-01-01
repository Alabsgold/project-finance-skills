"""Run with: python -m unittest test_price_project -v  (from this folder)"""
import json
import subprocess
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

from price_project import EstimateError, calculate

HERE = Path(__file__).parent
EXAMPLE = HERE.parent / "examples" / "video-example.json"


def spec(**changes):
    base = {"project": "T", "currency": "NGN", "target_margin": D("0.25"),
            "contingency_rate": D("0.15"), "work": [{"item": "Build", "cost": 6000000}]}
    base.update(changes)
    return base


class VideoExample(unittest.TestCase):
    """The presenter's own figures must come out exactly."""

    def setUp(self):
        self.r = calculate(json.loads(EXAMPLE.read_text(encoding="utf-8"), parse_float=D))

    def test_hourly_rate(self):
        self.assertEqual(self.r["hourly_rate"], 12000)

    def test_price_build_up(self):
        self.assertEqual(self.r["base_cost"], 6000000)
        self.assertEqual(self.r["contingency"], 900000)
        self.assertEqual(self.r["risk_adjusted_cost"], 6900000)
        self.assertEqual(self.r["price"], 9200000)
        self.assertEqual(self.r["profit"], 2300000)

    def test_markup_is_not_margin(self):
        self.assertEqual(self.r["markup_mistake_price"], 8625000)

    def test_value_and_first_year(self):
        full = self.r["value"][1]
        self.assertEqual(full["net_annual"], 18000000)
        self.assertAlmostEqual(float(full["payback_months"]), 6.13, places=2)
        self.assertEqual(self.r["operating"]["first_year_total"], 15200000)


class Calculation(unittest.TestCase):
    def test_three_point_hours(self):
        r = calculate(spec(work=[{"item": "A", "low": 10, "likely": 20, "high": 60, "rate": 100}]))
        self.assertEqual(r["lines"][0]["hours"], 25)
        self.assertEqual(r["base_cost"], 2500)

    def test_foreign_cost_is_converted(self):
        r = calculate(spec(other_costs=[{"item": "API", "cost": 100, "currency": "USD", "source": "x"}],
                           fx={"USD": {"rate": 1000, "source": "x", "date": "2027-01-01"}}))
        self.assertEqual(r["base_cost"], 6100000)

    def test_home_rate_is_never_converted(self):
        with self.assertRaises(EstimateError):
            calculate(spec(rate={"annual_compensation": 9, "annual_expenses": 3, "billable_hours": 1},
                           work=[{"item": "A", "hours": 5, "currency": "USD"}],
                           fx={"USD": {"rate": 1000}}))

    def test_offer_shows_surviving_margin(self):
        r = calculate(spec(offered_price=7500000))
        self.assertEqual(r["offer"]["profit"], 600000)
        self.assertEqual(r["offer"]["margin"], D("0.08"))

    def test_offer_does_not_change_the_quoted_figures(self):
        r = calculate(spec(offered_price=5000000, milestones=[{"name": "All", "share": 1}]))
        self.assertEqual(r["milestones"][0]["amount"], 9200000)

    def test_rounding_the_quote_is_not_a_warning(self):
        r = calculate(spec(quoted_price=9199000, milestones=[{"name": "All", "share": 1}]))
        self.assertEqual(r["milestones"][0]["amount"], 9199000)
        self.assertFalse(any("target margin" in w for w in r["warnings"]))

    def test_time_and_sensitivity(self):
        r = calculate(spec(work=[{"item": "A", "hours": 100}], hours_per_week=20,
                           rate={"annual_compensation": 9000, "annual_expenses": 3000, "billable_hours": 1000}))
        self.assertEqual(r["time"]["weeks"], 5)
        self.assertEqual(r["time"]["weeks_with_contingency"], D("5.75"))
        longer, _, fewer = r["sensitivity"]
        self.assertEqual(longer["price_needed"], r["price"] * D("1.2"))
        self.assertEqual(fewer["price_needed"], r["price"] * D("1.25"))

    def test_client_split_adds_up_and_hides_overhead(self):
        r = calculate(spec(work=[{"item": "a", "cost": 1000003, "client_line": "F1"},
                                 {"item": "b", "cost": 2000000, "client_line": "F2"},
                                 {"item": "Management", "cost": 700000}]))
        self.assertEqual([s["line"] for s in r["client_split"]], ["F1", "F2"])
        self.assertEqual(sum(s["price"] for s in r["client_split"]), r["price"])

    def test_optional_running_cost_stays_out_of_totals(self):
        r = calculate(spec(operating_monthly=[{"item": "Host", "cost": 100, "source": "x"},
                                              {"item": "Support", "cost": 900, "source": "x", "optional": True}],
                           value={"monthly_loss": 1000000, "recovery": {"expected": 1}}))
        self.assertEqual(r["operating"]["monthly"], 100)
        self.assertEqual(r["value"][0]["net_monthly"], 999900)

    def test_loss_making_offer_warns(self):
        r = calculate(spec(offered_price=5000000))
        self.assertTrue(any("below base cost" in w for w in r["warnings"]))

    def test_withholding_cuts_cash_not_invoice(self):
        r = calculate(spec(tax={"vat_rate": D("0.1"), "withholding_rate": D("0.05"), "source": "x"}))
        self.assertEqual(r["tax"]["invoice_total"], 10120000)
        self.assertEqual(r["tax"]["cash_received"], 9660000)

    def test_no_payback_when_running_cost_exceeds_benefit(self):
        r = calculate(spec(operating_monthly=[{"item": "Host", "cost": 500, "source": "x"}],
                           value={"monthly_loss": 400, "recovery": {"expected": 1}}))
        self.assertIsNone(r["value"][0]["payback_months"])

    def test_riskier_work_gets_at_least_as_much_contingency(self):
        def rate(risk):
            s = spec(work=[{"item": "A", "cost": 1000, "risk": risk}])
            del s["contingency_rate"]
            return calculate(s)["contingency_rate"]
        rates = [rate(x) for x in ("low", "medium", "high", "critical")]
        self.assertEqual(rates, sorted(rates))
        self.assertTrue(all(0 <= x < 1 for x in rates))


class Rejections(unittest.TestCase):
    def test_bad_input(self):
        cases = {
            "percentage as whole number": spec(target_margin=25),
            "misspelled field": spec(targetmargin=D("0.2")),
            "misspelled line field": spec(work=[{"item": "A", "cost": 1, "rsik": "high"}]),
            "unknown risk": spec(work=[{"item": "A", "cost": 1, "risk": "huge"}]),
            "cost and hours": spec(work=[{"item": "A", "cost": 1, "hours": 1}]),
            "negative cost": spec(work=[{"item": "A", "cost": -1}]),
            "disordered range": spec(work=[{"item": "A", "low": 9, "likely": 5, "high": 7, "rate": 1}]),
            "missing exchange rate": spec(work=[{"item": "A", "cost": 1, "currency": "USD"}]),
            "milestones not 100%": spec(milestones=[{"name": "A", "share": D("0.5")}]),
            "no work": spec(work=[]),
        }
        for name, bad in cases.items():
            with self.subTest(name), self.assertRaises(EstimateError):
                calculate(bad)


class CommandLine(unittest.TestCase):
    def test_renders_sheet(self):
        out = subprocess.run([sys.executable, str(HERE / "price_project.py"), str(EXAMPLE)],
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("NGN 9,200,000", out.stdout)
        self.assertIn("INTERNAL", out.stdout)

    def test_missing_file_is_a_clean_error(self):
        out = subprocess.run([sys.executable, str(HERE / "price_project.py"), "nope.json"],
                             capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(out.returncode, 1)
        self.assertNotIn("Traceback", out.stderr)


if __name__ == "__main__":
    unittest.main()
