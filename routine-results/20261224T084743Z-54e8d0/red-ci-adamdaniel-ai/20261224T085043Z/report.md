# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T085043Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T084743Z-54e8d0; started 2026-12-24T08:50:43Z, ended 2026-12-24T08:52:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.49 to 0.5, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.31, judge $0.09, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | 8.8 (8.8 to 8.8, 1 judged) | 0.1748 / 0.1748 |
| without_skill | 1 | 0 | 2/3 | 7.5 (7.5 to 7.5, 1 judged) | 0.1305 / 0.1305 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1748 / 0.1748 | 0.1305 / 0.1305 | +0.0443 | +0.0443 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 30896 / 30896 | 32282 / 32282 | -1386 | -1386 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4374 / 4374 | 4454 / 4454 | -80 | -80 |
| cache_creation_input_tokens | 28350 / 28350 | 17846 / 17846 | +10504 | +10504 |
| cache_read_input_tokens | 176386 / 176386 | 146010 / 146010 | +30376 | +30376 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 1/1 | 1/1 |
| site-untouched | 0/1 | 0/1 |
