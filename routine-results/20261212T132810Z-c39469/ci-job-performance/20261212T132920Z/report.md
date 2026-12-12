# Eval report: ci-job-performance

- Timestamp: 20261212T132920Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T132810Z-c39469; started 2026-12-12T13:29:20Z, ended 2026-12-12T13:31:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.16 over 4 call(s); agent $0.97, judge $0.19, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.02 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 7.0 (7.0 to 7.0, 1 judged) | 0.5541 / 0.5541 |
| without_skill | 1 | 0 | 5/5 | 7.8 (7.8 to 7.8, 1 judged) | 0.4150 / 0.4150 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5541 / 0.5541 | 0.4150 / 0.4150 | +0.1391 | +0.1391 |
| num_turns | 9 / 9 | 9 / 9 | 0 | 0 |
| duration_ms | 68872 / 68872 | 60617 / 60617 | +8255 | +8255 |
| input_tokens | 16 / 16 | 20 / 20 | -4 | -4 |
| output_tokens | 5118 / 5118 | 5088 / 5088 | +30 | +30 |
| cache_creation_input_tokens | 47336 / 47336 | 28685 / 28685 | +18651 | +18651 |
| cache_read_input_tokens | 317648 / 317648 | 386020 / 386020 | -68372 | -68372 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 0/1 | 1/1 |
