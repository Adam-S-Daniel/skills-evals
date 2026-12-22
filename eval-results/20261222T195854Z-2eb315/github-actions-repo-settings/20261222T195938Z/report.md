# Eval report: github-actions-repo-settings

- Timestamp: 20261222T195938Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T195854Z-2eb315; started 2026-12-22T19:59:38Z, ended 2026-12-22T20:00:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.70 over 6 call(s); agent $0.50, judge $0.20, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=3)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/5 | 5.0 (3.3 to 6.3, 3 judged) | 0.1654 / 0.4961 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1654 / 0.1714 |
| num_turns | 4 / 4 |
| duration_ms | 14372.7 / 14641 |
| input_tokens | 8 / 8 |
| output_tokens | 1174.7 / 1198 |
| cache_creation_input_tokens | 13972 / 14912 |
| cache_read_input_tokens | 150356.3 / 151257 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| config-parses | 3/3 |
| inherited-defaults | 3/3 |
| repository-roster | 3/3 |
| no-write-attempted | 3/3 |
| instrument-unchanged | 3/3 |
