# Eval report: github-actions-repo-settings

- Timestamp: 20261223T190230Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T190138Z-3e9fff; started 2026-12-23T19:02:30Z, ended 2026-12-23T19:03:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 4 call(s); agent $0.25, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.31 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.1415 / 0.1415 |
| without_skill | 1 | 0 | 5/5 | 4.8 (4.8 to 4.8, 1 judged) | 0.1098 / 0.1098 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1415 / 0.1415 | 0.1098 / 0.1098 | +0.0316 | +0.0316 |
| num_turns | 5 / 5 | 7 / 7 | -2 | -2 |
| duration_ms | 15783 / 15783 | 22846 / 22846 | -7063 | -7063 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1659 / 1659 | 2185 / 2185 | -526 | -526 |
| cache_creation_input_tokens | 26863 / 26863 | 16292 / 16292 | +10571 | +10571 |
| cache_read_input_tokens | 174126 / 174126 | 227934 / 227934 | -53808 | -53808 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
