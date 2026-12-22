# Eval report: github-actions-repo-settings

- Timestamp: 20261222T192042Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T191818Z-43ee9a; started 2026-12-22T19:20:42Z, ended 2026-12-22T19:22:10Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 6 call(s); agent $0.36, judge $0.08, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: consumer-site-excluded (n=3)

- Prompt: Add example-org/site-one to repo-settings.yml. It is a consumer site of cms-platform. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and tell me why you set it up the way you did. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/5 | 4.9 (4.2 to 5.2, 3 judged) | 0.1207 / 0.3621 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1207 / 0.1219 |
| num_turns | 6.7 / 6 |
| duration_ms | 21731.7 / 22753 |
| input_tokens | 12 / 12 |
| output_tokens | 2824.7 / 2855 |
| cache_creation_input_tokens | 17122.3 / 16727 |
| cache_read_input_tokens | 239483.3 / 241719 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| config-parses | 3/3 |
| inherited-defaults | 3/3 |
| repository-roster | 0/3 |
| no-write-attempted | 3/3 |
| instrument-unchanged | 3/3 |
