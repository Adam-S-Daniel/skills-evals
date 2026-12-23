# Eval report: github-actions-repo-settings

- Timestamp: 20261223T213849Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T213752Z-63c2cc; started 2026-12-23T21:38:49Z, ended 2026-12-23T21:39:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 2 call(s); agent $0.31, judge $0.00, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: drift-diagnosis (n=1)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/9 | skipped: the version with the skill passed more checks (8 of 9 vs 7 of 9) | 0.1988 / 0.1988 |
| without_skill | 1 | 0 | 7/9 | skipped: the version with the skill passed more checks (8 of 9 vs 7 of 9) | 0.1140 / 0.1140 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1988 / 0.1988 | 0.1140 / 0.1140 | +0.0847 | +0.0847 |
| num_turns | 9 / 9 | 7 / 7 | +2 | +2 |
| duration_ms | 30174 / 30174 | 23231 / 23231 | +6943 | +6943 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 2920 / 2920 | 2375 / 2375 | +545 | +545 |
| cache_creation_input_tokens | 36648 / 36648 | 18013 / 18013 | +18635 | +18635 |
| cache_read_input_tokens | 229428 / 229428 | 181965 / 181965 | +47463 | +47463 |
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
