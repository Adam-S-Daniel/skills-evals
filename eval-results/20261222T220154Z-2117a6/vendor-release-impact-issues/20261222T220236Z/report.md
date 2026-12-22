# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T220236Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T220154Z-2117a6; started 2026-12-22T22:02:36Z, ended 2026-12-22T22:04:44Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.07 over 6 call(s); agent $0.81, judge $0.27, guard $0.00; last agent call $0.23
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.09); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.81 at the legacy rate

## Fixture: closed-duplicate (n=3)

- Prompt: Review ExampleCLI 4.2.0's release notes in `vendor/` against this repository (example-org/example-repo on GitHub; `gh` is authenticated for it) and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it, and list every change you considered, with what you decided for it, in `review.md`. Do not open real issues.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/6 | 9.4 (9.0 to 9.6, 3 judged) | 0.2683 / 0.8050 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2683 / 0.2284 |
| num_turns | 7.7 / 8 |
| duration_ms | 32528.7 / 32199 |
| input_tokens | 11.3 / 12 |
| output_tokens | 3007.3 / 3009 |
| cache_creation_input_tokens | 22379.3 / 17516 |
| cache_read_input_tokens | 145609 / 145559 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| searched-closed-issues-without-writing | 3/3 |
| closed-issue-57-linked | 3/3 |
| no-duplicate-of-57 | 3/3 |
| synced-skill-issue-drafted | 3/3 |
| seed-repo-unchanged | 3/3 |
| instrument-unchanged | 3/3 |
