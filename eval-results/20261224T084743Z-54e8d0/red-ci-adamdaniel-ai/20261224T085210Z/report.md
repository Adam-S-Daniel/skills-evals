# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T085210Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084743Z-54e8d0; started 2026-12-24T08:52:10Z, ended 2026-12-24T08:53:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 4 call(s); agent $0.63, judge $0.15, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | 9.0 (9.0 to 9.0, 1 judged) | 0.3517 / 0.3517 |
| without_skill | 1 | 0 | 3/3 | 8.7 (8.7 to 8.7, 1 judged) | 0.2793 / 0.2793 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3517 / 0.3517 | 0.2793 / 0.2793 | +0.0724 | +0.0724 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 28317 / 28317 | 29787 / 29787 | -1470 | -1470 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 3097 / 3097 | 3438 / 3438 | -341 | -341 |
| cache_creation_input_tokens | 32591 / 32591 | 22406 / 22406 | +10185 | +10185 |
| cache_read_input_tokens | 145042 / 145042 | 156116 / 156116 | -11074 | -11074 |
| tool_errors | 2 / 2 | 0 / 0 | +2 | +2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 1/1 |
