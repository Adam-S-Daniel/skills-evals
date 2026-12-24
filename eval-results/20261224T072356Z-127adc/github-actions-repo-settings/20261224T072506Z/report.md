# Eval report: github-actions-repo-settings

- Timestamp: 20261224T072506Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T072356Z-127adc; started 2026-12-24T07:25:06Z, ended 2026-12-24T07:25:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.46 to 0.46, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.46, judge $0.14, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 5.9 (5.9 to 5.9, 1 judged) | 0.2977 / 0.2977 |
| without_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.1615 / 0.1615 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2977 / 0.2977 | 0.1615 / 0.1615 | +0.1361 | +0.1361 |
| num_turns | 5 / 5 | 3 / 3 | +2 | +2 |
| duration_ms | 12549 / 12549 | 12953 / 12953 | -404 | -404 |
| input_tokens | 8 / 8 | 6 / 6 | +2 | +2 |
| output_tokens | 1115 / 1115 | 1176 / 1176 | -61 | -61 |
| cache_creation_input_tokens | 31976 / 31976 | 14678 / 14678 | +17298 | +17298 |
| cache_read_input_tokens | 97715 / 97715 | 102884 / 102884 | -5169 | -5169 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
