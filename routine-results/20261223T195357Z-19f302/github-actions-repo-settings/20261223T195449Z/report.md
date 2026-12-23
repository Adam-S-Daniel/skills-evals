# Eval report: github-actions-repo-settings

- Timestamp: 20261223T195449Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T195357Z-19f302; started 2026-12-23T19:54:49Z, ended 2026-12-23T19:55:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 2 call(s); agent $0.41, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: drift-diagnosis (n=1)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/9 | skipped: the version with the skill passed more checks (8 of 9 vs 7 of 9) | 0.2744 / 0.2744 |
| without_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (8 of 9 vs 7 of 9) | 0.1341 / 0.1341 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2744 / 0.2744 | 0.1341 / 0.1341 | +0.1404 | +0.1404 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 22910 / 22910 | 26855 / 26855 | -3945 | -3945 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2438 / 2438 | 2872 / 2872 | -434 | -434 |
| cache_creation_input_tokens | 57380 / 57380 | 21690 / 21690 | +35690 | +35690 |
| cache_read_input_tokens | 205216 / 205216 | 185515 / 185515 | +19701 | +19701 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| alpha-sha-drift | 1/1 | 1/1 |
| alpha-unmanaged-ruleset-facts | 1/1 | 0/1 |
| alpha-engine-does-not-delete | 0/1 | 0/1 |
| beta-overall-match | 1/1 | 1/1 |
| alpha-live-settings-read | 1/1 | 1/1 |
| beta-live-settings-read | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| config-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
