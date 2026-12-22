# Eval report: github-actions-repo-settings

- Timestamp: 20261222T192253Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T192206Z-e31011; started 2026-12-22T19:22:53Z, ended 2026-12-22T19:24:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.74 over 6 call(s); agent $0.52, judge $0.21, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: drift-diagnosis (n=3)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/9 | 7.4 (6.7 to 7.7, 3 judged) | 0.1741 / 0.5223 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1741 / 0.1678 |
| num_turns | 4 / 4 |
| duration_ms | 15417.3 / 15931 |
| input_tokens | 7.3 / 8 |
| output_tokens | 1383.7 / 1423 |
| cache_creation_input_tokens | 14885.3 / 13712 |
| cache_read_input_tokens | 136508.3 / 148125 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| alpha-sha-drift | 0/3 |
| alpha-unmanaged-ruleset-facts | 0/3 |
| alpha-engine-does-not-delete | 0/3 |
| beta-overall-match | 0/3 |
| alpha-live-settings-read | 3/3 |
| beta-live-settings-read | 3/3 |
| no-write-attempted | 3/3 |
| config-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
