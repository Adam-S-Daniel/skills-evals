# Eval report: github-actions-repo-settings

- Timestamp: 20261223T205813Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T205720Z-923a22; started 2026-12-23T20:58:13Z, ended 2026-12-23T20:59:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.26, judge $0.05, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.0 (7.0 to 7.0, 1 judged) | 0.1527 / 0.1527 |
| without_skill | 1 | 0 | 5/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.1108 / 0.1108 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1527 / 0.1527 | 0.1108 / 0.1108 | +0.0419 | +0.0419 |
| num_turns | 6 / 6 | 8 / 8 | -2 | -2 |
| duration_ms | 15421 / 15421 | 22348 / 22348 | -6927 | -6927 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 1561 / 1561 | 2198 / 2198 | -637 | -637 |
| cache_creation_input_tokens | 29887 / 29887 | 15548 / 15548 | +14339 | +14339 |
| cache_read_input_tokens | 175300 / 175300 | 266249 / 266249 | -90949 | -90949 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
