# Eval report: github-actions-repo-settings

- Timestamp: 20261224T024212Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023637Z-b84bad; started 2026-12-24T02:42:12Z, ended 2026-12-24T02:43:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.30 over 4 call(s); agent $0.25, judge $0.05, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.30 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 3.8 (3.8 to 3.8, 1 judged) | 0.1438 / 0.1438 |
| without_skill | 1 | 0 | 5/5 | 5.2 (5.2 to 5.2, 1 judged) | 0.1059 / 0.1059 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1438 / 0.1438 | 0.1059 / 0.1059 | +0.0379 | +0.0379 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 17898 / 17898 | 21382 / 21382 | -3484 | -3484 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1728 / 1728 | 1816 / 1816 | -88 | -88 |
| cache_creation_input_tokens | 27256 / 27256 | 16238 / 16238 | +11018 | +11018 |
| cache_read_input_tokens | 174943 / 174943 | 227468 / 227468 | -52525 | -52525 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
