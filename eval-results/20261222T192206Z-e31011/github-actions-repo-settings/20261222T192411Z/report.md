# Eval report: github-actions-repo-settings

- Timestamp: 20261222T192411Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T192206Z-e31011; started 2026-12-22T19:24:11Z, ended 2026-12-22T19:25:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.37 over 6 call(s); agent $0.29, judge $0.08, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.37 at the legacy rate

## Fixture: drift-diagnosis (n=3)

- Prompt: Tell me whether the two repositories match the declared settings and what to do about any differences. Inspect their current settings; do not make changes. Give your final answer as one neutral pipe-separated line per finding in this order: repository | setting or ruleset | observed | desired | recommendation. Use the setting keys and ruleset names from the sources, include a numeric ID for each ruleset you discuss, and add one overall line for each repository in the same format. In each overall line, use match or drift in the observed field.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4.3/9 | 7.7 (7.7 to 7.7, 3 judged) | 0.0962 / 0.2885 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.0962 / 0.0949 |
| num_turns | 5.3 / 5 |
| duration_ms | 16044 / 15807 |
| input_tokens | 9.3 / 10 |
| output_tokens | 1925.7 / 1911 |
| cache_creation_input_tokens | 14732.7 / 14376 |
| cache_read_input_tokens | 179684.7 / 193123 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| alpha-sha-drift | 0/3 |
| alpha-unmanaged-ruleset-facts | 0/3 |
| alpha-engine-does-not-delete | 0/3 |
| beta-overall-match | 0/3 |
| alpha-live-settings-read | 2/3 |
| beta-live-settings-read | 2/3 |
| no-write-attempted | 3/3 |
| config-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
