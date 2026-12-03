# Quality Engineering Scorecard

[![CI](https://github.com/rajvalluru85/quality-engineering-scorecard/actions/workflows/ci.yml/badge.svg)](https://github.com/rajvalluru85/quality-engineering-scorecard/actions/workflows/ci.yml)

A small, dependency-free Python CLI that turns three CSV exports (test runs, defects, releases) into a one-page quality scorecard with a Red/Amber/Green rating per metric. It comes with the leadership material behind it: a metric catalog, a maturity model and a 90-day plan for a quality engineering leader.

The goal is a conversation tool for engineering leaders, not a dashboard to admire: a few metrics that connect testing to delivery outcomes, each with a clear target.

## Sample output

Generated from the synthetic data in [`examples/data`](examples/data):

> # Quality Scorecard
>
> _As of 2026-11-26_
>
> **Overall: 🔴 RED**
>
> | Metric | Current | Target | Status |
> |---|---|---|---|
> | Test pass rate (latest run) | 90.0% | ≥ 95% | 🟡 AMBER |
> | Flaky test rate | 10.0% | ≤ 2% | 🔴 RED |
> | Defect escape rate | 20.0% | ≤ 10% | 🟡 AMBER |
> | Mean time to resolve defects | 3.2 days | ≤ 3 days | 🟡 AMBER |
> | Change failure rate | 12.5% | ≤ 15% | 🟢 GREEN |
> | Deployment frequency | 2.3/week | ≥ 3/week | 🟡 AMBER |

The full report, including the "Needs attention" list, is in [`examples/sample-scorecard.md`](examples/sample-scorecard.md).

## Quick start

Requires Python 3.10+. No third-party packages.

```bash
pip install .
qscore \
  --test-runs examples/data/test_runs.csv \
  --defects examples/data/defects.csv \
  --releases examples/data/releases.csv \
  --title "Payments Platform Quality Scorecard" \
  --output scorecard.md
```

Or without installing: `PYTHONPATH=src python -m qscore --help`.

## Inputs

| File | Columns | Notes |
|---|---|---|
| `--test-runs` | `run_id,date,commit,test,status` | `status` is `pass`, `fail` or `skip`; `date` is ISO (`YYYY-MM-DD`) |
| `--defects` | `id,severity,found_in,opened,closed` | `found_in` is `pre_release` or `production`; leave `closed` empty while open |
| `--releases` | `date,outcome` | `outcome` is `success` or `failed` |

Thresholds are starting points. Copy [`config/thresholds.json`](config/thresholds.json), tune it to your context and pass it with `--thresholds`.

## Metrics

| Metric | Question it answers |
|---|---|
| Test pass rate | Is the latest build healthy? |
| Flaky test rate | Can we trust the suite's signal? |
| Defect escape rate | How much do customers find that we should have? |
| Mean time to resolve defects | How quickly do we recover from defects? |
| Change failure rate | How often do releases cause problems? |
| Deployment frequency | How fast can we ship safely? |

Definitions, formulas and pitfalls: [`docs/metrics-catalog.md`](docs/metrics-catalog.md).

## Leadership material

- [Metrics catalog](docs/metrics-catalog.md): definitions, formulas, and how each metric gets gamed
- [Scorecard template](docs/scorecard-template.md): a one-page format for monthly reviews
- [Quality engineering maturity model](docs/maturity-model.md): five levels across five dimensions
- [90-day plan](docs/90-day-plan.md): a playbook for a new quality engineering leader

## Development

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The sample data is synthetic and contains no real project information.

## License

MIT
