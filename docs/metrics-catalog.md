# Metrics Catalog

Each metric below has one job: connect testing activity to a delivery or customer outcome. Thresholds in `config/thresholds.json` are starting points; calibrate them against your own baseline and risk profile.

## Test pass rate (latest run)

- **Formula:** passed / (passed + failed) in the most recent run. Skipped tests are excluded.
- **Why it matters:** a fast read on build health.
- **Watch out for:** teams can raise it by deleting or skipping hard tests. Track skipped counts next to it, and never read it alone.

## Flaky test rate

- **Formula:** tests with both a pass and a fail on the same commit / distinct executed tests.
- **Why it matters:** flaky tests teach people to ignore red builds. Trust in the suite is the real asset.
- **Watch out for:** retries can hide flakiness. Measure before retries are applied, or report retried-then-passed tests separately.

## Defect escape rate

- **Formula:** defects found in production / all defects found.
- **Why it matters:** the clearest measure of what testing missed.
- **Watch out for:** it improves if production issues go unreported. Pair it with customer-impact data, and agree on one definition of "found in production".

## Mean time to resolve defects

- **Formula:** average days from opened to closed, over closed defects only.
- **Why it matters:** shows how quickly the team recovers and whether defects age.
- **Watch out for:** averages hide long tails, and open defects are excluded. Review the oldest open defects alongside it.

## Change failure rate

- **Formula:** failed releases / all releases. A release fails if it needs a rollback, hotfix or incident response.
- **Why it matters:** links quality to delivery outcomes. It is one of the four DORA delivery metrics.
- **Watch out for:** low release volume makes the rate noisy. Agree on what counts as failed before measuring.

## Deployment frequency

- **Formula:** releases / weeks in the observed window (minimum one week).
- **Why it matters:** quality enables speed. Slow, large releases usually carry more risk.
- **Watch out for:** frequency without stability is just churn. Read it together with change failure rate.

## Principles for using the scorecard

1. Report trends, not single points. Compare against the previous period.
2. Show metrics in pairs that balance each other: speed with stability, pass rate with skips.
3. Use the scorecard to decide what to fix next, not to rank people or teams.
4. Change a threshold only with a written reason.
