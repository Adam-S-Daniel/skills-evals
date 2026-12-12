# Eval report: ci-job-performance

- Timestamp: 20261212T192909Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T192801Z-83a92a; started 2026-12-12T19:29:09Z, ended 2026-12-12T19:31:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.26 to 0.27, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.22 over 4 call(s); agent $1.03, judge $0.19, guard $0.00; last agent call $0.42
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.09); Fable meter 0.03 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.2 (8.2 to 8.2, 1 judged) | 0.6059 / 0.6059 |
| without_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.4209 / 0.4209 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6059 / 0.6059 | 0.4209 / 0.4209 | +0.1849 | +0.1849 |
| num_turns | 10 / 10 | 9 / 9 | +1 | +1 |
| duration_ms | 66693 / 66693 | 60514 / 60514 | +6179 | +6179 |
| input_tokens | 22 / 22 | 18 / 18 | +4 | +4 |
| output_tokens | 5545 / 5545 | 4732 / 4732 | +813 | +813 |
| cache_creation_input_tokens | 50496 / 50496 | 31226 / 31226 | +19270 | +19270 |
| cache_read_input_tokens | 423902 / 423902 | 347204 / 347204 | +76698 | +76698 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
