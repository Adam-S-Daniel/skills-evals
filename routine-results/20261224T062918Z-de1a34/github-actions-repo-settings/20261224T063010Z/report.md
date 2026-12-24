# Eval report: github-actions-repo-settings

- Timestamp: 20261224T063010Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T062918Z-de1a34; started 2026-12-24T06:30:10Z, ended 2026-12-24T06:31:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.50, judge $0.13, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.3240 / 0.3240 |
| without_skill | 1 | 0 | 5/5 | 5.9 (5.9 to 5.9, 1 judged) | 0.1719 / 0.1719 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3240 / 0.3240 | 0.1719 / 0.1719 | +0.1521 | +0.1521 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 15660 / 15660 | 20845 / 20845 | -5185 | -5185 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 1415 / 1415 | 1265 / 1265 | +150 | +150 |
| cache_creation_input_tokens | 33357 / 33357 | 14776 / 14776 | +18581 | +18581 |
| cache_read_input_tokens | 144151 / 144151 | 141833 / 141833 | +2318 | +2318 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
