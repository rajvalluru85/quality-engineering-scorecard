# Quality Engineering Maturity Model

Use this to locate a team honestly, then pick one dimension to move up a level. Skipping levels rarely holds.

| Dimension | 1. Ad hoc | 2. Managed | 3. Defined | 4. Measured | 5. Optimizing |
|---|---|---|---|---|---|
| **Strategy** | Testing happens late and depends on individuals | A test plan exists per project | A shared quality strategy with a test pyramid | Strategy driven by risk and data | Strategy adapts continuously to production signals |
| **Automation** | A few scripts owned by one person | Regression suite exists but is brittle | Architected framework: page objects, reusable data layer, coding standards | Suite health is tracked (flakiness, run time, coverage of critical paths) | Self-healing and selective execution cut feedback time |
| **Pipeline** | Manual builds and manual regression | CI runs builds; tests run on a schedule | Tests gate merges and releases | Parallel and sharded runs with fast, reliable feedback | Progressive delivery with automated rollback |
| **Measurement** | No metrics, or only counts of test cases | Defect counts reported after the fact | A consistent metric set reviewed monthly | Metrics tied to delivery outcomes, with targets and trends | Metrics drive prioritization and investment decisions |
| **Culture** | QA is a separate phase | QA and dev coordinate at handoffs | Developers own unit and API tests; QA owns strategy and risk | Quality is a shared team goal with shared metrics | Teams learn from every escape and share practices across teams |

## How to use it

1. Rate each dimension from 1 to 5 with the team, using evidence rather than opinion.
2. Pick the weakest dimension that blocks delivery speed or customer trust.
3. Set one measurable outcome for the next quarter, such as "flaky rate under 2%".
4. Re-assess every six months.
