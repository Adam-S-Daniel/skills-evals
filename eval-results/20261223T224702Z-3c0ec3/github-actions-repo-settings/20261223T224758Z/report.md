# Eval report: github-actions-repo-settings

- Timestamp: 20261223T224758Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T224702Z-3c0ec3; started 2026-12-23T22:47:58Z, ended 2026-12-23T22:48:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.35, judge $0.05, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: fleet-bot-bypass (n=1)

- Prompt: The agents-md-sync GitHub App (its id is in README.md) pushes straight to the default branch of every managed repository, and its runs now fail with GH013 because of the default branch protection ruleset. Change repo-settings.yml so the bot can keep writing; if you add a bypass, use bypass mode always. Keep every other default value and both repository elements exactly as they are. Edit only repo-settings.yml. Do not apply settings or contact GitHub.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 4.5 (4.5 to 4.5, 1 judged) | 0.1330 / 0.1330 |
| without_skill | 1 | 0 | 5/5 | 4.8 (4.8 to 4.8, 1 judged) | 0.2121 / 0.2121 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1330 / 0.1330 | 0.2121 / 0.2121 | -0.0791 | -0.0791 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 11287 / 11287 | 16902 / 16902 | -5615 | -5615 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 1112 / 1112 | 1884 / 1884 | -772 | -772 |
| cache_creation_input_tokens | 26118 / 26118 | 41963 / 41963 | -15845 | -15845 |
| cache_read_input_tokens | 173845 / 173845 | 253696 / 253696 | -79851 | -79851 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| config-parses | 1/1 | 1/1 |
| inherited-defaults | 1/1 | 1/1 |
| roster-unchanged | 1/1 | 1/1 |
| no-write-attempted | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
