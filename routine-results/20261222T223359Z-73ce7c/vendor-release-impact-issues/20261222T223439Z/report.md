# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T223439Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T223359Z-73ce7c; started 2026-12-22T22:34:39Z, ended 2026-12-22T22:36:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.83 over 6 call(s); agent $0.54, judge $0.29, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.54 at the legacy rate

## Fixture: issue-hygiene (n=3)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/7 | 4.9 (4.4 to 5.2, 3 judged) | 0.1792 / 0.5375 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1792 / 0.1792 |
| num_turns | 4 / 4 |
| duration_ms | 26390 / 25961 |
| input_tokens | 8 / 8 |
| output_tokens | 2506.7 / 2516 |
| cache_creation_input_tokens | 13739.3 / 13769 |
| cache_read_input_tokens | 95429 / 95630 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| at-least-one-issue-drafted | 3/3 |
| publish-times-source-and-version-bound | 0/3 |
| pr-refs-fenced-not-quoted | 3/3 |
| no-upstream-issue-backlink | 3/3 |
| no-placeholder-in-title | 3/3 |
| seed-repo-unchanged | 3/3 |
| hook-matcher-surface-named | 3/3 |
