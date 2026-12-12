# Eval report: ci-job-performance

- Timestamp: 20261212T170435Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T170331Z-7eb135; started 2026-12-12T17:04:35Z, ended 2026-12-12T17:07:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.24, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 4 call(s); agent $1.10, judge $0.20, guard $0.00; last agent call $0.46
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 6.4 (6.4 to 6.4, 1 judged) | 0.6406 / 0.6406 |
| without_skill | 1 | 0 | 5/5 | 7.4 (7.4 to 7.4, 1 judged) | 0.4640 / 0.4640 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6406 / 0.6406 | 0.4640 / 0.4640 | +0.1766 | +0.1766 |
| num_turns | 13 / 13 | 9 / 9 | +4 | +4 |
| duration_ms | 85099 / 85099 | 80746 / 80746 | +4353 | +4353 |
| input_tokens | 28 / 28 | 20 / 20 | +8 | +8 |
| output_tokens | 6877 / 6877 | 5370 / 5370 | +1507 | +1507 |
| cache_creation_input_tokens | 47663 / 47663 | 33075 / 33075 | +14588 | +14588 |
| cache_read_input_tokens | 567592 / 567592 | 426477 / 426477 | +141115 | +141115 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 0/1 | 1/1 |
