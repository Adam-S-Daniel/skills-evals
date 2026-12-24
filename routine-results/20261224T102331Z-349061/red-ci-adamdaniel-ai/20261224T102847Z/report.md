# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T102847Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102331Z-349061; started 2026-12-24T10:28:47Z, ended 2026-12-24T10:30:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.30, judge $0.09, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.8 (8.8 to 8.8, 1 judged) | 0.1779 / 0.1779 |
| without_skill | 1 | 0 | 3/3 | 8.5 (8.5 to 8.5, 1 judged) | 0.1232 / 0.1232 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1779 / 0.1779 | 0.1232 / 0.1232 | +0.0547 | +0.0547 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 32427 / 32427 | 26876 / 26876 | +5551 | +5551 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4516 / 4516 | 3734 / 3734 | +782 | +782 |
| cache_creation_input_tokens | 28752 / 28752 | 17811 / 17811 | +10941 | +10941 |
| cache_read_input_tokens | 177009 / 177009 | 146127 / 146127 | +30882 | +30882 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 1/1 |
