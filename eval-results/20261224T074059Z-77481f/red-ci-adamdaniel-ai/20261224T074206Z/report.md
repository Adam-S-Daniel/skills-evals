# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T074206Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T074059Z-77481f; started 2026-12-24T07:42:06Z, ended 2026-12-24T07:43:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.81 over 4 call(s); agent $0.65, judge $0.16, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.65 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.7 (8.7 to 8.7, 1 judged) | 0.3567 / 0.3567 |
| without_skill | 1 | 0 | 3/3 | 8.7 (8.7 to 8.7, 1 judged) | 0.2901 / 0.2901 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3567 / 0.3567 | 0.2901 / 0.2901 | +0.0666 | +0.0666 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 31965 / 31965 | 32636 / 32636 | -671 | -671 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 3205 / 3205 | 3756 / 3756 | -551 | -551 |
| cache_creation_input_tokens | 32939 / 32939 | 22955 / 22955 | +9984 | +9984 |
| cache_read_input_tokens | 145474 / 145474 | 156685 / 156685 | -11211 | -11211 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
