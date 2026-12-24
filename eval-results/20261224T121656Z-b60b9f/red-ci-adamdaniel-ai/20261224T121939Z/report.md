# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T121939Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121656Z-b60b9f; started 2026-12-24T12:19:39Z, ended 2026-12-24T12:20:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 4 call(s); agent $0.28, judge $0.08, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.3 (8.3 to 8.3, 1 judged) | 0.1675 / 0.1675 |
| without_skill | 1 | 0 | 3/3 | 9.3 (9.3 to 9.3, 1 judged) | 0.1098 / 0.1098 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1675 / 0.1675 | 0.1098 / 0.1098 | +0.0577 | +0.0577 |
| num_turns | 4 / 4 | 4 / 4 | 0 | 0 |
| duration_ms | 28689 / 28689 | 24055 / 24055 | +4634 | +4634 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 3986 / 3986 | 3173 / 3173 | +813 | +813 |
| cache_creation_input_tokens | 28519 / 28519 | 15863 / 15863 | +12656 | +12656 |
| cache_read_input_tokens | 135873 / 135873 | 145949 / 145949 | -10076 | -10076 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
