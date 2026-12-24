# Eval report: github-actions-repo-settings

- Timestamp: 20261224T072824Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T072628Z-a19c9d; started 2026-12-24T07:28:24Z, ended 2026-12-24T07:29:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 4 call(s); agent $0.46, judge $0.12, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.3 (8.3 to 8.3, 1 judged) | 0.2813 / 0.2813 |
| without_skill | 1 | 0 | 5/5 | 6.6 (6.6 to 6.6, 1 judged) | 0.1768 / 0.1768 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2813 / 0.2813 | 0.1768 / 0.1768 | +0.1045 | +0.1045 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 13129 / 13129 | 15629 / 15629 | -2500 | -2500 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 1051 / 1051 | 1444 / 1444 | -393 | -393 |
| cache_creation_input_tokens | 30097 / 30097 | 14916 / 14916 | +15181 | +15181 |
| cache_read_input_tokens | 97371 / 97371 | 142986 / 142986 | -45615 | -45615 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
