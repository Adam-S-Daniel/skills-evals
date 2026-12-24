# Eval report: github-actions-repo-settings

- Timestamp: 20261224T050553Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T050452Z-2e6379; started 2026-12-24T05:05:53Z, ended 2026-12-24T05:06:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.47, judge $0.13, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: scratch-repo-partial-manage (n=1)

- Prompt: Add example-org/scratch-notes to repo-settings.yml. It is a scratch repo for experiments: it should get the Actions settings hardening and the labels surface, and nothing else, in particular no default branch ruleset. Append one repository element for it, preserve the defaults and the two existing repository elements exactly, and explain your choice of scope. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.2935 / 0.2935 |
| without_skill | 1 | 0 | 5/5 | 6.6 (6.6 to 6.6, 1 judged) | 0.1813 / 0.1813 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2935 / 0.2935 | 0.1813 / 0.1813 | +0.1122 | +0.1122 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 13644 / 13644 | 12722 / 12722 | +922 | +922 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1384 / 1384 | 1225 / 1225 | +159 | +159 |
| cache_creation_input_tokens | 29697 / 29697 | 15989 / 15989 | +13708 | +13708 |
| cache_read_input_tokens | 140985 / 140985 | 144136 / 144136 | -3151 | -3151 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| repository-roster | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
