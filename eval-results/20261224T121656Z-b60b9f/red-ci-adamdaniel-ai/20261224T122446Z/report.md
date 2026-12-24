# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T122446Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121656Z-b60b9f; started 2026-12-24T12:24:46Z, ended 2026-12-24T12:26:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.30, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 8.8 (8.8 to 8.8, 1 judged) | 0.1743 / 0.1743 |
| without_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.1263 / 0.1263 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1743 / 0.1743 | 0.1263 / 0.1263 | +0.0480 | +0.0480 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 32761 / 32761 | 29497 / 29497 | +3264 | +3264 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4312 / 4312 | 4079 / 4079 | +233 | +233 |
| cache_creation_input_tokens | 28340 / 28340 | 17708 / 17708 | +10632 | +10632 |
| cache_read_input_tokens | 177566 / 177566 | 146573 / 146573 | +30993 | +30993 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
