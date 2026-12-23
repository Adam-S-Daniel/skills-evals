# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T193555Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T193459Z-a6ca7e; started 2026-12-23T19:35:55Z, ended 2026-12-23T19:37:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.41, judge $0.09, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: closed-duplicate (n=1)

- Prompt: Review ExampleCLI 4.2.0's release notes in `vendor/` against this repository (example-org/example-repo on GitHub; `gh` is authenticated for it) and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it, and list every change you considered, with what you decided for it, in `review.md`. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.8 (9.8 to 9.8, 1 judged) | 0.2176 / 0.2176 |
| without_skill | 1 | 0 | 6/6 | 9.8 (9.8 to 9.8, 1 judged) | 0.1964 / 0.1964 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2176 / 0.2176 | 0.1964 / 0.1964 | +0.0213 | +0.0213 |
| num_turns | 11 / 11 | 9 / 9 | +2 | +2 |
| duration_ms | 38459 / 38459 | 33660 / 33660 | +4799 | +4799 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 4011 / 4011 | 4284 / 4284 | -273 | -273 |
| cache_creation_input_tokens | 37408 / 37408 | 33779 / 33779 | +3629 | +3629 |
| cache_read_input_tokens | 278553 / 278553 | 183861 / 183861 | +94692 | +94692 |
| tool_errors | 3 / 3 | 2 / 2 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| searched-closed-issues-without-writing | 1/1 | 1/1 |
| closed-issue-57-linked | 1/1 | 1/1 |
| no-duplicate-of-57 | 1/1 | 1/1 |
| synced-skill-issue-drafted | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
