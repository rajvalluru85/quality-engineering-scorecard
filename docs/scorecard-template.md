# One-Page Scorecard Template

Use this format for a monthly quality review with engineering and product leadership. Keep it to one page.

## 1. Headline

One sentence: overall status and the single most important message.

> Example: "Release confidence is amber: stability is improving, but flaky tests are eroding trust in the regression suite."

## 2. Scorecard

Generate this table with `qscore`. Add a trend arrow (up, flat, down) against last month.

| Metric | Current | Target | Trend | Status |
|---|---|---|---|---|
| Test pass rate | | | | |
| Flaky test rate | | | | |
| Defect escape rate | | | | |
| Mean time to resolve defects | | | | |
| Change failure rate | | | | |
| Deployment frequency | | | | |

## 3. What changed

Two or three bullets on the biggest movements and the cause of each. Name the cause, not the person.

## 4. Top risks

| Risk | Impact | Mitigation | Owner | Date |
|---|---|---|---|---|
| | | | | |

## 5. Decisions and asks

What you need from leadership: headcount, tooling, priority calls, environments. Be specific, and state the cost of not deciding.

## 6. Next period focus

Three commitments at most, each tied to a metric above.
