# Eval report: github-actions-repo-settings

- Timestamp: 20261224T024013Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023914Z-9f6579; started 2026-12-24T02:40:13Z, ended 2026-12-24T02:41:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 4 call(s); agent $0.46, judge $0.12, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.3 (7.3 to 7.3, 1 judged) | 0.2768 / 0.2768 |
| without_skill | 1 | 0 | 5/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.1843 / 0.1843 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2768 / 0.2768 | 0.1843 / 0.1843 | +0.0925 | +0.0925 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 10887 / 10887 | 24661 / 24661 | -13774 | -13774 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 1111 / 1111 | 1758 / 1758 | -647 | -647 |
| cache_creation_input_tokens | 29408 / 29408 | 14095 / 14095 | +15313 | +15313 |
| cache_read_input_tokens | 96621 / 96621 | 181730 / 181730 | -85109 | -85109 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
