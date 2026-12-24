# Eval report: github-actions-repo-settings

- Timestamp: 20261224T042309Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041747Z-863c72; started 2026-12-24T04:23:09Z, ended 2026-12-24T04:23:58Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.33 over 4 call(s); agent $0.28, judge $0.05, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.33 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 1.0 (1.0 to 1.0, 1 judged) | 0.1824 / 0.1824 |
| without_skill | 1 | 0 | 5/5 | 6.6 (6.6 to 6.6, 1 judged) | 0.1006 / 0.1006 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1824 / 0.1824 | 0.1006 / 0.1006 | +0.0818 | +0.0818 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 14836 / 14836 | 18085 / 18085 | -3249 | -3249 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 1163 / 1163 | 1646 / 1646 | -483 | -483 |
| cache_creation_input_tokens | 36668 / 36668 | 16337 / 16337 | +20331 | +20331 |
| cache_read_input_tokens | 240291 / 240291 | 187473 / 187473 | +52818 | +52818 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
