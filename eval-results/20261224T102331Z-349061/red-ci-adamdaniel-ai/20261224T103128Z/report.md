# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T103128Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102331Z-349061; started 2026-12-24T10:31:28Z, ended 2026-12-24T10:32:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 4 call(s); agent $0.29, judge $0.08, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.0 (8.0 to 8.0, 1 judged) | 0.1645 / 0.1645 |
| without_skill | 1 | 0 | 3/3 | 9.5 (9.5 to 9.5, 1 judged) | 0.1288 / 0.1288 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1645 / 0.1645 | 0.1288 / 0.1288 | +0.0357 | +0.0357 |
| num_turns | 4 / 4 | 6 / 6 | -2 | -2 |
| duration_ms | 26343 / 26343 | 21416 / 21416 | +4927 | +4927 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 3691 / 3691 | 2858 / 2858 | +833 | +833 |
| cache_creation_input_tokens | 28493 / 28493 | 21128 / 21128 | +7365 | +7365 |
| cache_read_input_tokens | 135925 / 135925 | 157160 / 157160 | -21235 | -21235 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 1/1 |
