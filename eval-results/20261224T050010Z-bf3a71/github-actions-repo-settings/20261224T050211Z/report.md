# Eval report: github-actions-repo-settings

- Timestamp: 20261224T050211Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T050010Z-bf3a71; started 2026-12-24T05:02:11Z, ended 2026-12-24T05:03:15Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.42 to 0.42, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.32 over 4 call(s); agent $0.27, judge $0.05, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.32 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.1546 / 0.1546 |
| without_skill | 1 | 0 | 5/5 | 4.2 (4.2 to 4.2, 1 judged) | 0.1107 / 0.1107 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1546 / 0.1546 | 0.1107 / 0.1107 | +0.0439 | +0.0439 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 23273 / 23273 | 21964 / 21964 | +1309 | +1309 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 1847 / 1847 | 1926 / 1926 | -79 | -79 |
| cache_creation_input_tokens | 28534 / 28534 | 17097 / 17097 | +11437 | +11437 |
| cache_read_input_tokens | 219699 / 219699 | 230413 / 230413 | -10714 | -10714 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
