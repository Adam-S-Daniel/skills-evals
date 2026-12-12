# Eval report: ci-job-performance

- Timestamp: 20261212T123613Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T123500Z-3dd05c; started 2026-12-12T12:36:13Z, ended 2026-12-12T12:39:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.19 to 0.19, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.45 over 4 call(s); agent $1.20, judge $0.25, guard $0.00; last agent call $0.49
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.11); Fable meter 0.03 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.2 (8.2 to 8.2, 1 judged) | 0.7101 / 0.7101 |
| without_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.4941 / 0.4941 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7101 / 0.7101 | 0.4941 / 0.4941 | +0.2160 | +0.2160 |
| num_turns | 11 / 11 | 9 / 9 | +2 | +2 |
| duration_ms | 82216 / 82216 | 65588 / 65588 | +16628 | +16628 |
| input_tokens | 24 / 24 | 20 / 20 | +4 | +4 |
| output_tokens | 6489 / 6489 | 5697 / 5697 | +792 | +792 |
| cache_creation_input_tokens | 60283 / 60283 | 36337 / 36337 | +23946 | +23946 |
| cache_read_input_tokens | 440595 / 440595 | 415193 / 415193 | +25402 | +25402 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
