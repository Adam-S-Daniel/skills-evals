# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T074745Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T074059Z-77481f; started 2026-12-24T07:47:45Z, ended 2026-12-24T07:49:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 2 call(s); agent $0.69, judge $0.00, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.4028 / 0.4028 |
| without_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (3 of 3 vs 2 of 3) | 0.2869 / 0.2869 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4028 / 0.4028 | 0.2869 / 0.2869 | +0.1159 | +0.1159 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 47403 / 47403 | 33004 / 33004 | +14399 | +14399 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4141 / 4141 | 3829 / 3829 | +312 | +312 |
| cache_creation_input_tokens | 34006 / 34006 | 22389 / 22389 | +11617 | +11617 |
| cache_read_input_tokens | 239292 / 239292 | 155674 / 155674 | +83618 | +83618 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 1/1 | 0/1 |
