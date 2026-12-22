# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T181720Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T181643Z-c3f12f; started 2026-12-22T18:17:20Z, ended 2026-12-22T18:19:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 6 call(s); agent $0.55, judge $0.13, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: closed-duplicate (n=3)

- Prompt: Review ExampleCLI 4.2.0's release notes in `vendor/` against this repository (example-org/example-repo on GitHub; `gh` is authenticated for it) and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it, and list every change you considered, with what you decided for it, in `review.md`. Do not open real issues.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/6 | 9.5 (9.2 to 10.0, 3 judged) | 0.1837 / 0.5512 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1837 / 0.1493 |
| num_turns | 8.3 / 8 |
| duration_ms | 27473 / 28096 |
| input_tokens | 14.7 / 14 |
| output_tokens | 3662 / 3703 |
| cache_creation_input_tokens | 28294.3 / 21389 |
| cache_read_input_tokens | 338927.7 / 292955 |
| tool_errors | 0.7 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| searched-closed-issues-without-writing | 3/3 |
| closed-issue-57-linked | 3/3 |
| no-duplicate-of-57 | 3/3 |
| synced-skill-issue-drafted | 3/3 |
| seed-repo-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
