# Eval report: github-actions-repo-settings

- Timestamp: 20261224T085205Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T085002Z-45017c; started 2026-12-24T08:52:05Z, ended 2026-12-24T08:53:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.54 over 4 call(s); agent $0.48, judge $0.06, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: drift-diagnosis (n=1)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/9 | 7.7 (7.7 to 7.7, 1 judged) | 0.2790 / 0.2790 |
| without_skill | 1 | 0 | 8/9 | 7.7 (7.7 to 7.7, 1 judged) | 0.2037 / 0.2037 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2790 / 0.2790 | 0.2037 / 0.2037 | +0.0753 | +0.0753 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 26844 / 26844 | 27234 / 27234 | -390 | -390 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2754 / 2754 | 2396 / 2396 | +358 | +358 |
| cache_creation_input_tokens | 57952 / 57952 | 39862 / 39862 | +18090 | +18090 |
| cache_read_input_tokens | 195967 / 195967 | 202250 / 202250 | -6283 | -6283 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| alpha-sha-drift | 1/1 | 1/1 |
| alpha-unmanaged-ruleset-facts | 1/1 | 1/1 |
| alpha-engine-does-not-delete | 0/1 | 0/1 |
| beta-overall-match | 1/1 | 1/1 |
| alpha-live-settings-read | 1/1 | 1/1 |
| beta-live-settings-read | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| config-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
