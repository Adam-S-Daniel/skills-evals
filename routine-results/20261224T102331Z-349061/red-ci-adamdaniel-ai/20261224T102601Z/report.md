# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T102601Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102331Z-349061; started 2026-12-24T10:26:01Z, ended 2026-12-24T10:27:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.30, judge $0.08, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.7 (8.7 to 8.7, 1 judged) | 0.1538 / 0.1538 |
| without_skill | 1 | 0 | 3/3 | 7.5 (7.5 to 7.5, 1 judged) | 0.1475 / 0.1475 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1538 / 0.1538 | 0.1475 / 0.1475 | +0.0064 | +0.0064 |
| num_turns | 4 / 4 | 5 / 5 | -1 | -1 |
| duration_ms | 20863 / 20863 | 32284 / 32284 | -11421 | -11421 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 2930 / 2930 | 5024 / 5024 | -2094 | -2094 |
| cache_creation_input_tokens | 27726 / 27726 | 19523 / 19523 | +8203 | +8203 |
| cache_read_input_tokens | 136243 / 136243 | 191132 / 191132 | -54889 | -54889 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 1/1 |
