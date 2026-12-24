# Eval report: github-actions-repo-settings

- Timestamp: 20261224T062451Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T062149Z-f51947; started 2026-12-24T06:24:51Z, ended 2026-12-24T06:25:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.44 to 0.44, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.56 over 4 call(s); agent $0.43, judge $0.13, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.2746 / 0.2746 |
| without_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.1561 / 0.1561 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2746 / 0.2746 | 0.1561 / 0.1561 | +0.1185 | +0.1185 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 10811 / 10811 | 15207 / 15207 | -4396 | -4396 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1061 / 1061 | 1168 / 1168 | -107 | -107 |
| cache_creation_input_tokens | 29250 / 29250 | 13070 / 13070 | +16180 | +16180 |
| cache_read_input_tokens | 96556 / 96556 | 140570 / 140570 | -44014 | -44014 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
