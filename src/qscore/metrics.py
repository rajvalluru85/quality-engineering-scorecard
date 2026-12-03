"""Pure functions that turn raw QA and delivery records into metric values."""
from __future__ import annotations

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path
from statistics import mean
from typing import Iterable

Row = dict[str, str]
EXECUTED = {"pass", "fail"}


def read_csv(path: str | Path) -> list[Row]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def pass_rate(test_runs: Iterable[Row]) -> float:
    """Share of executed tests that passed in the most recent run (skips ignored)."""
    rows = list(test_runs)
    if not rows:
        raise ValueError("no test runs provided")
    latest = max((r["date"], r["run_id"]) for r in rows)
    executed = [r for r in rows if (r["date"], r["run_id"]) == latest and r["status"] in EXECUTED]
    if not executed:
        raise ValueError("the latest run has no executed tests")
    return sum(r["status"] == "pass" for r in executed) / len(executed)


def flaky_rate(test_runs: Iterable[Row]) -> float:
    """Share of tests that both passed and failed on the same commit."""
    outcomes: dict[tuple[str, str], set[str]] = defaultdict(set)
    tests: set[str] = set()
    for r in test_runs:
        if r["status"] not in EXECUTED:
            continue
        tests.add(r["test"])
        outcomes[(r["test"], r["commit"])].add(r["status"])
    if not tests:
        raise ValueError("no executed tests provided")
    flaky = {test for (test, _), seen in outcomes.items() if len(seen) > 1}
    return len(flaky) / len(tests)


def defect_escape_rate(defects: Iterable[Row]) -> float:
    """Share of all defects that were found in production."""
    rows = list(defects)
    if not rows:
        raise ValueError("no defects provided")
    return sum(r["found_in"] == "production" for r in rows) / len(rows)


def mean_time_to_resolve_days(defects: Iterable[Row]) -> float:
    """Average days from opened to closed, over closed defects only."""
    durations = [
        (date.fromisoformat(r["closed"]) - date.fromisoformat(r["opened"])).days
        for r in defects
        if r.get("closed")
    ]
    if not durations:
        raise ValueError("no closed defects provided")
    return mean(durations)


def change_failure_rate(releases: Iterable[Row]) -> float:
    """Share of releases that failed."""
    rows = list(releases)
    if not rows:
        raise ValueError("no releases provided")
    return sum(r["outcome"] == "failed" for r in rows) / len(rows)


def deploy_frequency_per_week(releases: Iterable[Row]) -> float:
    """Releases per week across the observed window (window is at least one week)."""
    dates = sorted(date.fromisoformat(r["date"]) for r in releases)
    if not dates:
        raise ValueError("no releases provided")
    weeks = max((dates[-1] - dates[0]).days / 7, 1.0)
    return len(dates) / weeks
