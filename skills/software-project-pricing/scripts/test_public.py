"""Regression checks for public CLI inputs and isolated installs."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal as D
from pathlib import Path

from price_project import EstimateError, calculate, render
from test_price_project import spec

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


class PricingChecks(unittest.TestCase):
    def test_dashboard_example_and_reduced_scope(self):
        path = HERE.parent / "examples/dashboard.json"
        data = json.loads(path.read_text(encoding="utf8"), parse_float=D)
        result = calculate(data)
        self.assertEqual(result["price"], 6000)
        self.assertEqual(result["offer"]["profit"], -300)
        del data["quoted_price"]
        data["work"].pop()
        smaller = calculate(data)
        self.assertEqual(smaller["price"], 4500)
        self.assertEqual(smaller["time"]["weeks_with_contingency"], D("3.6"))

    def test_invalid_structures(self):
        for data in [None, [], spec(work="x"), spec(work=[None]), spec(tax=[]),
                     spec(currency=" "), spec(fx=[]), spec(fx={"USD": []}),
                     spec(value={"monthly_loss": 5, "recovery": [1]}),
                     spec(operating_monthly=[{"item": "x", "cost": 1, "optional": "false"}]),
                     spec(work=[{"item": "x", "cost": 1, "rate": 2}])]:
            with self.subTest(data=data), self.assertRaises(EstimateError):
                calculate(data)

    def test_zero_exchange_rate(self):
        with self.assertRaisesRegex(EstimateError, "positive"):
            calculate(spec(fx={"USD": {"rate": 0}}))

    def test_duplicate_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"project":"one","project":"two"}')
            run = subprocess.run([sys.executable, str(HERE / "price_project.py"), str(path)],
                                 capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("duplicate field", run.stderr)
            self.assertNotIn("Traceback", run.stderr)

    def test_cents_reconcile(self):
        result = calculate(spec(quoted_price=D("10.01"),
                                work=[{"item": n, "client_line": n, "cost": 1} for n in "ABC"],
                                milestones=[{"name": n, "share": D("0.5")} for n in "AB"]))
        self.assertEqual([x["amount"] for x in result["milestones"]], [D("5.01"), D("5")])
        self.assertEqual([x["price"] for x in result["client_split"]], [D("3.34"), D("3.34"), D("3.33")])
        self.assertIn("NGN 10.01", render(result))

    def test_small_deliverable_in_large_quote(self):
        result = calculate(spec(quoted_price=100001, work=[
            {"item": "One", "client_line": "Small", "cost": 1},
            {"item": "Two", "client_line": "Large", "cost": 100000}]))
        self.assertEqual(result["client_split"][0]["price"], 1)


@unittest.skipUnless((ROOT / "docs/codex-routing.md").is_file(),
                     "Installer tests require the source repository")
class Installer(unittest.TestCase):
    def test_isolated_install_and_conflict(self):
        for target, suffix in [("claude", "md"), ("codex", "toml")]:
            with self.subTest(target=target), tempfile.TemporaryDirectory() as tmp:
                home = Path(tmp) / ("." + target)
                env = dict(os.environ, HOME=tmp, USERPROFILE=tmp, CODEX_HOME=str(home))
                def run(*extra):
                    return subprocess.run([sys.executable, str(ROOT / "install.py"),
                                           "--target", target, *extra], cwd=tmp, env=env,
                                          capture_output=True, text=True)
                self.assertEqual(run("--check").returncode, 1)
                self.assertFalse(home.exists())
                self.assertEqual(run().returncode, 0)
                self.assertEqual(run().returncode, 0)
                self.assertEqual(run("--check").returncode, 0)
                role = home / "agents" / ("project-finance-expert." + suffix)
                self.assertTrue(role.exists())
                self.assertEqual(len(list((home / "skills").glob("*/SKILL.md"))),
                                 6 if target == "codex" else 5)
                role.write_text("my edits")
                self.assertEqual(run().returncode, 1)
                self.assertEqual(role.read_text(), "my edits")
