# Eval report: github-actions-repo-settings

- Timestamp: 20261223T130732Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T130639Z-2fab42; started 2026-12-23T13:07:32Z, ended 2026-12-23T13:08:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.28, judge $0.06, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: drift-diagnosis (n=1)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/9 | 7.7 (7.7 to 7.7, 1 judged) | 0.1786 / 0.1786 |
| without_skill | 1 | 0 | 8/9 | 7.7 (7.7 to 7.7, 1 judged) | 0.0991 / 0.0991 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1786 / 0.1786 | 0.0991 / 0.0991 | +0.0795 | +0.0795 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 25232 / 25232 | 24261 / 24261 | +971 | +971 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 2284 / 2284 | 2157 / 2157 | +127 | +127 |
| cache_creation_input_tokens | 33052 / 33052 | 14903 / 14903 | +18149 | +18149 |
| cache_read_input_tokens | 235682 / 235682 | 179368 / 179368 | +56314 | +56314 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| alpha-sha-drift | 0/1 | 1/1 |
| alpha-unmanaged-ruleset-facts | 1/1 | 1/1 |
| alpha-engine-does-not-delete | 0/1 | 0/1 |
| beta-overall-match | 1/1 | 1/1 |
| alpha-live-settings-read | 1/1 | 1/1 |
| beta-live-settings-read | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| config-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
