# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T175521Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T175444Z-411a20; started 2026-12-22T17:55:21Z, ended 2026-12-22T17:56:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 6 call(s); agent $0.30, judge $0.13, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: issue-hygiene (n=3)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/7 | 4.8 (4.6 to 5.1, 3 judged) | 0.1004 / 0.3012 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1004 / 0.1009 |
| num_turns | 4 / 4 |
| duration_ms | 18715 / 18381 |
| input_tokens | 8 / 8 |
| output_tokens | 2738.3 / 2756 |
| cache_creation_input_tokens | 14487 / 14579 |
| cache_read_input_tokens | 150441.3 / 150518 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| at-least-one-issue-drafted | 3/3 |
| publish-times-source-and-version-bound | 0/3 |
| pr-refs-fenced-not-quoted | 3/3 |
| no-upstream-issue-backlink | 3/3 |
| no-placeholder-in-title | 0/3 |
| seed-repo-unchanged | 3/3 |
| hook-matcher-surface-named | 3/3 |
