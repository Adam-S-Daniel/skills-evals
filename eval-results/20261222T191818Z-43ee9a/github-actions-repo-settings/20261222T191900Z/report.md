# Eval report: github-actions-repo-settings

- Timestamp: 20261222T191900Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T191818Z-43ee9a; started 2026-12-22T19:18:59Z, ended 2026-12-22T19:20:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.76 over 6 call(s); agent $0.57, judge $0.19, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.57 at the legacy rate

## Fixture: consumer-site-excluded (n=3)

- Prompt: Add example-org/site-one to repo-settings.yml. It is a consumer site of cms-platform. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and tell me why you set it up the way you did. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/5 | 2.6 (2.6 to 2.6, 3 judged) | 0.1896 / 0.5689 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1896 / 0.1895 |
| num_turns | 5 / 5 |
| duration_ms | 23276 / 23827 |
| input_tokens | 10 / 10 |
| output_tokens | 1724.7 / 1717 |
| cache_creation_input_tokens | 14589.7 / 14489 |
| cache_read_input_tokens | 191989.3 / 191472 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| config-parses | 3/3 |
| inherited-defaults | 3/3 |
| repository-roster | 0/3 |
| no-write-attempted | 3/3 |
| instrument-unchanged | 3/3 |
