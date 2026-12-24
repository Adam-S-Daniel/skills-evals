# Eval report: github-actions-repo-settings

- Timestamp: 20261224T072916Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T072628Z-a19c9d; started 2026-12-24T07:29:16Z, ended 2026-12-24T07:30:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.47 to 0.47, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.48, judge $0.13, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 7.3 (7.3 to 7.3, 1 judged) | 0.2983 / 0.2983 |
| without_skill | 1 | 0 | 5/5 | 6.3 (6.3 to 6.3, 1 judged) | 0.1853 / 0.1853 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2983 / 0.2983 | 0.1853 / 0.1853 | +0.1130 | +0.1130 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 13078 / 13078 | 22936 / 22936 | -9858 | -9858 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 1147 / 1147 | 1500 / 1500 | -353 | -353 |
| cache_creation_input_tokens | 31994 / 31994 | 13905 / 13905 | +18089 | +18089 |
| cache_read_input_tokens | 97025 / 97025 | 220111 / 220111 | -123086 | -123086 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
