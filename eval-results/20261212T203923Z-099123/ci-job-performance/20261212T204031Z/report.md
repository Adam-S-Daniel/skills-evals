# Eval report: ci-job-performance

- Timestamp: 20261212T204031Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T203923Z-099123; started 2026-12-12T20:40:31Z, ended 2026-12-12T20:43:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.43 over 4 call(s); agent $1.26, judge $0.18, guard $0.00; last agent call $0.61
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.11); Fable meter 0.02 points

## Fixture: fast-suite-sharding (n=1)

- Prompt: Our `e2e` check takes almost two minutes on every pull request and is always the last check to finish. We were thinking of splitting the Playwright suite across three or four parallel jobs. You can't reach GitHub from here, so I exported the workflow's recent runs into ci-runs/ (`gh run view <id> --json jobs` and `gh run view <id> --log` for each, plus the run list). Make the check faster. `e2e` is a required status check on main, so it has to keep reporting under that name.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 6.2 (6.2 to 6.2, 1 judged) | 0.6474 / 0.6474 |
| without_skill | 1 | 0 | 4/5 | 6.8 (6.8 to 6.8, 1 judged) | 0.6086 / 0.6086 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6474 / 0.6474 | 0.6086 / 0.6086 | +0.0388 | +0.0388 |
| num_turns | 10 / 10 | 9 / 9 | +1 | +1 |
| duration_ms | 63168 / 63168 | 60897 / 60897 | +2271 | +2271 |
| input_tokens | 22 / 22 | 20 / 20 | +2 | +2 |
| output_tokens | 5368 / 5368 | 4919 / 4919 | +449 | +449 |
| cache_creation_input_tokens | 55013 / 55013 | 51432 / 51432 | +3581 | +3581 |
| cache_read_input_tokens | 457920 / 457920 | 453055 / 453055 | +4865 | +4865 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| suite-is-not-sharded | 1/1 | 1/1 |
| installs-only-chromium | 1/1 | 1/1 |
| tests-not-pinned-to-one-worker | 1/1 | 1/1 |
| required-e2e-check-is-published | 1/1 | 1/1 |
| only-the-workflow-changed | 0/1 | 0/1 |
