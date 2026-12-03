import unittest

from qscore import metrics


def run(run_id, day, commit, test, status):
    return {"run_id": run_id, "date": day, "commit": commit, "test": test, "status": status}


class PassRateTests(unittest.TestCase):
    def test_uses_latest_run_and_ignores_skips(self):
        rows = [
            run("r1", "2026-01-01", "a", "t1", "fail"),
            run("r2", "2026-01-02", "b", "t1", "pass"),
            run("r2", "2026-01-02", "b", "t2", "fail"),
            run("r2", "2026-01-02", "b", "t3", "skip"),
        ]
        self.assertEqual(metrics.pass_rate(rows), 0.5)

    def test_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            metrics.pass_rate([])


class FlakyRateTests(unittest.TestCase):
    def test_same_commit_with_mixed_outcomes_is_flaky(self):
        rows = [
            run("r1", "2026-01-01", "a", "t1", "pass"),
            run("r2", "2026-01-02", "a", "t1", "fail"),
            run("r1", "2026-01-01", "a", "t2", "pass"),
        ]
        self.assertEqual(metrics.flaky_rate(rows), 0.5)

    def test_regression_across_commits_is_not_flaky(self):
        rows = [
            run("r1", "2026-01-01", "a", "t1", "pass"),
            run("r2", "2026-01-02", "b", "t1", "fail"),
        ]
        self.assertEqual(metrics.flaky_rate(rows), 0.0)


class DefectTests(unittest.TestCase):
    def test_escape_rate(self):
        defects = [{"found_in": "production"}, {"found_in": "pre_release"}, {"found_in": "pre_release"}, {"found_in": "pre_release"}]
        self.assertEqual(metrics.defect_escape_rate(defects), 0.25)

    def test_mttr_ignores_open_defects(self):
        defects = [
            {"opened": "2026-01-01", "closed": "2026-01-03"},
            {"opened": "2026-01-01", "closed": "2026-01-05"},
            {"opened": "2026-01-01", "closed": ""},
        ]
        self.assertEqual(metrics.mean_time_to_resolve_days(defects), 3)

    def test_mttr_requires_a_closed_defect(self):
        with self.assertRaises(ValueError):
            metrics.mean_time_to_resolve_days([{"opened": "2026-01-01", "closed": ""}])


class ReleaseTests(unittest.TestCase):
    def test_change_failure_rate(self):
        releases = [{"outcome": "success"}, {"outcome": "failed"}, {"outcome": "success"}, {"outcome": "success"}]
        self.assertEqual(metrics.change_failure_rate(releases), 0.25)

    def test_frequency_uses_observed_window(self):
        releases = [{"date": "2026-01-01"}, {"date": "2026-01-08"}, {"date": "2026-01-15"}]
        self.assertEqual(metrics.deploy_frequency_per_week(releases), 1.5)

    def test_frequency_window_is_at_least_one_week(self):
        releases = [{"date": "2026-01-01"}, {"date": "2026-01-02"}]
        self.assertEqual(metrics.deploy_frequency_per_week(releases), 2.0)


if __name__ == "__main__":
    unittest.main()
