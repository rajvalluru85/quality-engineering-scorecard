"""Rate metric values against thresholds and roll them up."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from . import metrics

GREEN, AMBER, RED = "GREEN", "AMBER", "RED"
SEVERITY = {GREEN: 0, AMBER: 1, RED: 2}

# Starting points, not universal truths. Override with --thresholds (see config/thresholds.json).
DEFAULT_THRESHOLDS = {
    "pass_rate": {"direction": "higher_better", "green": 0.95, "amber": 0.90},
    "flaky_rate": {"direction": "lower_better", "green": 0.02, "amber": 0.05},
    "defect_escape_rate": {"direction": "lower_better", "green": 0.10, "amber": 0.20},
    "mttr_days": {"direction": "lower_better", "green": 3, "amber": 7},
    "change_failure_rate": {"direction": "lower_better", "green": 0.15, "amber": 0.30},
    "deploy_frequency": {"direction": "higher_better", "green": 3, "amber": 1},
}


@dataclass(frozen=True)
class Result:
    key: str
    label: str
    unit: str  # percent | days | per_week
    value: float
    rating: str
    target: str


def format_value(value: float, unit: str) -> str:
    if unit == "percent":
        return f"{value * 100:.1f}%"
    if unit == "days":
        return f"{value:.1f} days"
    return f"{value:.1f}/week"


def _format_target(value: float, unit: str, direction: str) -> str:
    sign = "≥" if direction == "higher_better" else "≤"
    if unit == "percent":
        return f"{sign} {value * 100:g}%"
    if unit == "days":
        return f"{sign} {value:g} days"
    return f"{sign} {value:g}/week"


def rate(value: float, spec: dict) -> str:
    green, amber = spec["green"], spec["amber"]
    if spec["direction"] == "higher_better":
        return GREEN if value >= green else AMBER if value >= amber else RED
    return GREEN if value <= green else AMBER if value <= amber else RED


def load_thresholds(path: str | Path) -> dict:
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def build(
    test_runs: Iterable[dict],
    defects: Iterable[dict],
    releases: Iterable[dict],
    thresholds: dict,
) -> list[Result]:
    test_runs, defects, releases = list(test_runs), list(defects), list(releases)
    computed = [
        ("pass_rate", "Test pass rate (latest run)", "percent", metrics.pass_rate(test_runs)),
        ("flaky_rate", "Flaky test rate", "percent", metrics.flaky_rate(test_runs)),
        ("defect_escape_rate", "Defect escape rate", "percent", metrics.defect_escape_rate(defects)),
        ("mttr_days", "Mean time to resolve defects", "days", metrics.mean_time_to_resolve_days(defects)),
        ("change_failure_rate", "Change failure rate", "percent", metrics.change_failure_rate(releases)),
        ("deploy_frequency", "Deployment frequency", "per_week", metrics.deploy_frequency_per_week(releases)),
    ]
    results = []
    for key, label, unit, value in computed:
        spec = thresholds[key]
        results.append(
            Result(key, label, unit, value, rate(value, spec), _format_target(spec["green"], unit, spec["direction"]))
        )
    return results


def overall(results: Iterable[Result]) -> str:
    return max((r.rating for r in results), key=SEVERITY.__getitem__, default=GREEN)
