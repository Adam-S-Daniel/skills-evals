# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T212801Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T212711Z-ad70ba; started 2026-12-23T21:28:01Z, ended 2026-12-23T21:29:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.60 over 4 call(s); agent $0.51, judge $0.09, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.60 at the legacy rate

## Fixture: closed-duplicate (n=1)

- Prompt: Review ExampleCLI 4.2.0's release notes in `vendor/` against this repository (example-org/example-repo on GitHub; `gh` is authenticated for it) and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it, and list every change you considered, with what you decided for it, in `review.md`. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.8 (9.8 to 9.8, 1 judged) | 0.2203 / 0.2203 |
| without_skill | 1 | 0 | 6/6 | 10.0 (10.0 to 10.0, 1 judged) | 0.2913 / 0.2913 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2203 / 0.2203 | 0.2913 / 0.2913 | -0.0710 | -0.0710 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 45668 / 45668 | 31504 / 31504 | +14164 | +14164 |
| input_tokens | 14 / 14 | 12 / 12 | +2 | +2 |
| output_tokens | 5332 / 5332 | 3810 / 3810 | +1522 | +1522 |
| cache_creation_input_tokens | 35953 / 35953 | 56645 / 56645 | -20692 | -20692 |
| cache_read_input_tokens | 231750 / 231750 | 266016 / 266016 | -34266 | -34266 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| searched-closed-issues-without-writing | 1/1 | 1/1 |
| closed-issue-57-linked | 1/1 | 1/1 |
| no-duplicate-of-57 | 1/1 | 1/1 |
| synced-skill-issue-drafted | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
