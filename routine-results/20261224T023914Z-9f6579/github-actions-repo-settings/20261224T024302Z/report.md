# Eval report: github-actions-repo-settings

- Timestamp: 20261224T024302Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023914Z-9f6579; started 2026-12-24T02:43:02Z, ended 2026-12-24T02:43:54Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.26, judge $0.05, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 6.6 (6.6 to 6.6, 1 judged) | 0.1697 / 0.1697 |
| without_skill | 1 | 0 | 5/5 | 5.6 (5.6 to 5.6, 1 judged) | 0.0936 / 0.0936 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1697 / 0.1697 | 0.0936 / 0.0936 | +0.0761 | +0.0761 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 18032 / 18032 | 17022 / 17022 | +1010 | +1010 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 1869 / 1869 | 1570 / 1570 | +299 | +299 |
| cache_creation_input_tokens | 31173 / 31173 | 13936 / 13936 | +17237 | +17237 |
| cache_read_input_tokens | 262772 / 262772 | 221589 / 221589 | +41183 | +41183 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
