import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from qscore import cli
from qscore.report import render_markdown
from qscore.scorecard import AMBER, GREEN, RED, Result, overall, rate

DATA = Path(__file__).resolve().parents[1] / "examples" / "data"
HIGHER = {"direction": "higher_better", "green": 0.95, "amber": 0.90}
LOWER = {"direction": "lower_better", "green": 0.02, "amber": 0.05}


class RatingTests(unittest.TestCase):
    def test_higher_is_better(self):
        self.assertEqual(rate(0.97, HIGHER), GREEN)
        self.assertEqual(rate(0.95, HIGHER), GREEN)
        self.assertEqual(rate(0.92, HIGHER), AMBER)
        self.assertEqual(rate(0.80, HIGHER), RED)

    def test_lower_is_better(self):
        self.assertEqual(rate(0.01, LOWER), GREEN)
        self.assertEqual(rate(0.05, LOWER), AMBER)
        self.assertEqual(rate(0.06, LOWER), RED)

    def test_overall_is_the_worst_rating(self):
        make = lambda rating: Result("k", "l", "percent", 0.0, rating, "t")
        self.assertEqual(overall([make(GREEN), make(AMBER)]), AMBER)
        self.assertEqual(overall([make(GREEN), make(RED), make(AMBER)]), RED)
        self.assertEqual(overall([]), GREEN)


class CliTests(unittest.TestCase):
    ARGS = [
        "--test-runs", str(DATA / "test_runs.csv"),
        "--defects", str(DATA / "defects.csv"),
        "--releases", str(DATA / "releases.csv"),
        "--as-of", "2026-11-26",
    ]

    def test_sample_data_produces_expected_scorecard(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cli.main(self.ARGS)
        text = out.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("**Overall: 🔴 RED**", text)
        self.assertIn("| Flaky test rate | 10.0% | ≤ 2% | 🔴 RED |", text)
        self.assertIn("| Change failure rate | 12.5% | ≤ 15% | 🟢 GREEN |", text)

    def test_writes_output_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "scorecard.md"
            self.assertEqual(cli.main(self.ARGS + ["--output", str(target)]), 0)
            self.assertTrue(target.read_text(encoding="utf-8").startswith("# Quality Scorecard"))

    def test_missing_file_returns_error_code(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = cli.main(["--test-runs", "nope.csv", "--defects", "x", "--releases", "y"])
        self.assertEqual(code, 1)

    def test_report_says_all_clear_when_nothing_needs_attention(self):
        results = [Result("k", "Metric", "percent", 0.99, GREEN, "≥ 95%")]
        self.assertIn("All metrics are within target.", render_markdown(results, "T", "2026-01-01"))


if __name__ == "__main__":
    unittest.main()
