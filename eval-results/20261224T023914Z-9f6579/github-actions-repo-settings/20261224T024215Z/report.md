# Eval report: github-actions-repo-settings

- Timestamp: 20261224T024215Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023914Z-9f6579; started 2026-12-24T02:42:15Z, ended 2026-12-24T02:43:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.57 over 4 call(s); agent $0.44, judge $0.13, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 3.3 (3.3 to 3.3, 1 judged) | 0.2820 / 0.2820 |
| without_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.1601 / 0.1601 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2820 / 0.2820 | 0.1601 / 0.1601 | +0.1218 | +0.1218 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 10064 / 10064 | 13471 / 13471 | -3407 | -3407 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1011 / 1011 | 1264 / 1264 | -253 | -253 |
| cache_creation_input_tokens | 30291 / 30291 | 13315 / 13315 | +16976 | +16976 |
| cache_read_input_tokens | 96947 / 96947 | 141518 / 141518 | -44571 | -44571 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
