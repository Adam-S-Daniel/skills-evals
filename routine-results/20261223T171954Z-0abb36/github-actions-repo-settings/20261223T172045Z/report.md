# Eval report: github-actions-repo-settings

- Timestamp: 20261223T172045Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T171954Z-0abb36; started 2026-12-23T17:20:45Z, ended 2026-12-23T17:21:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 4 call(s); agent $0.26, judge $0.06, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 3.9 (3.9 to 3.9, 1 judged) | 0.1622 / 0.1622 |
| without_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.0954 / 0.0954 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1622 / 0.1622 | 0.0954 / 0.0954 | +0.0667 | +0.0667 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 24730 / 24730 | 15961 / 15961 | +8769 | +8769 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2009 / 2009 | 1593 / 1593 | +416 | +416 |
| cache_creation_input_tokens | 30000 / 30000 | 15273 / 15273 | +14727 | +14727 |
| cache_read_input_tokens | 220455 / 220455 | 183845 / 183845 | +36610 | +36610 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
