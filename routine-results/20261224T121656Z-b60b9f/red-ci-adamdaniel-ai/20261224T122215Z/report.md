# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T122215Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121656Z-b60b9f; started 2026-12-24T12:22:15Z, ended 2026-12-24T12:23:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 2 call(s); agent $0.33, judge $0.00, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1754 / 0.1754 |
| without_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.1561 / 0.1561 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1754 / 0.1754 | 0.1561 / 0.1561 | +0.0194 | +0.0194 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 31343 / 31343 | 29775 / 29775 | +1568 | +1568 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 4050 / 4050 | 4151 / 4151 | -101 | -101 |
| cache_creation_input_tokens | 29240 / 29240 | 23789 / 23789 | +5451 | +5451 |
| cache_read_input_tokens | 179607 / 179607 | 193674 / 193674 | -14067 | -14067 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 0/1 |
