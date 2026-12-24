# Eval report: github-actions-repo-settings

- Timestamp: 20261224T042031Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T041747Z-863c72; started 2026-12-24T04:20:31Z, ended 2026-12-24T04:21:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.4 to 0.41, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.58 over 4 call(s); agent $0.45, judge $0.13, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.2800 / 0.2800 |
| without_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.1657 / 0.1657 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2800 / 0.2800 | 0.1657 / 0.1657 | +0.1144 | +0.1144 |
| num_turns | 5 / 5 | 4 / 4 | +1 | +1 |
| duration_ms | 9822 / 9822 | 11599 / 11599 | -1777 | -1777 |
| input_tokens | 8 / 8 | 8 / 8 | 0 | 0 |
| output_tokens | 964 / 964 | 1113 / 1113 | -149 | -149 |
| cache_creation_input_tokens | 30153 / 30153 | 14363 / 14363 | +15790 | +15790 |
| cache_read_input_tokens | 97553 / 97553 | 142390 / 142390 | -44837 | -44837 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
