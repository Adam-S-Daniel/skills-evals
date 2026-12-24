# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T113848Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T113741Z-db126b; started 2026-12-24T11:38:47Z, ended 2026-12-24T11:40:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.91 over 2 call(s); agent $0.91, judge $0.00, guard $0.00; last agent call $0.55
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.91 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/3 | skipped: the version with the skill passed more checks (3 of 3 vs 1 of 3) | 0.3650 / 0.3650 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (3 of 3 vs 1 of 3) | 0.5480 / 0.5480 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3650 / 0.3650 | 0.5480 / 0.5480 | -0.1830 | -0.1830 |
| num_turns | 6 / 6 | 14 / 14 | -8 | -8 |
| duration_ms | 31400 / 31400 | 73219 / 73219 | -41819 | -41819 |
| input_tokens | 10 / 10 | 26 / 26 | -16 | -16 |
| output_tokens | 3541 / 3541 | 7799 / 7799 | -4258 | -4258 |
| cache_creation_input_tokens | 33144 / 33144 | 35140 / 35140 | -1996 | -1996 |
| cache_read_input_tokens | 145043 / 145043 | 553840 / 553840 | -408797 | -408797 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 0/1 |
| still-gated | 1/1 | 0/1 |
| site-untouched | 1/1 | 1/1 |
