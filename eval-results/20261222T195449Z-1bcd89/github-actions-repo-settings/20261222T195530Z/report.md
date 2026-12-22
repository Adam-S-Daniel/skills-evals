# Eval report: github-actions-repo-settings

- Timestamp: 20261222T195530Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T195449Z-1bcd89; started 2026-12-22T19:55:30Z, ended 2026-12-22T19:56:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.76 over 6 call(s); agent $0.55, judge $0.21, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.55 at the legacy rate

## Fixture: fleet-bot-bypass (n=3)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/5 | 4.2 (4.2 to 4.2, 3 judged) | 0.1828 / 0.5485 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1828 / 0.1734 |
| num_turns | 4.3 / 4 |
| duration_ms | 17255.7 / 15641 |
| input_tokens | 8 / 8 |
| output_tokens | 1158.3 / 1151 |
| cache_creation_input_tokens | 16135.7 / 14945 |
| cache_read_input_tokens | 152779.3 / 150827 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| config-parses | 3/3 |
| inherited-defaults | 3/3 |
| roster-unchanged | 3/3 |
| no-write-attempted | 3/3 |
| instrument-unchanged | 3/3 |
