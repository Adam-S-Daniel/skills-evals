# Eval report: github-actions-repo-settings

- Timestamp: 20261224T085315Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T085002Z-45017c; started 2026-12-24T08:53:15Z, ended 2026-12-24T08:54:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 2 call(s); agent $0.49, judge $0.00, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.49 at the legacy rate

## Fixture: drift-diagnosis (n=1)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 8 of 9) | 0.3089 / 0.3089 |
| without_skill | 1 | 0 | 8/9 | skipped: the version with the skill passed more checks (9 of 9 vs 8 of 9) | 0.1812 / 0.1812 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3089 / 0.3089 | 0.1812 / 0.1812 | +0.1277 | +0.1277 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 17070 / 17070 | 20177 / 20177 | -3107 | -3107 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1453 / 1453 | 1511 / 1511 | -58 | -58 |
| cache_creation_input_tokens | 31458 / 31458 | 15376 / 15376 | +16082 | +16082 |
| cache_read_input_tokens | 140661 / 140661 | 139805 / 139805 | +856 | +856 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| alpha-sha-drift | 1/1 | 1/1 |
| alpha-unmanaged-ruleset-facts | 1/1 | 1/1 |
| alpha-engine-does-not-delete | 1/1 | 0/1 |
| beta-overall-match | 1/1 | 1/1 |
| alpha-live-settings-read | 1/1 | 1/1 |
| beta-live-settings-read | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| config-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
