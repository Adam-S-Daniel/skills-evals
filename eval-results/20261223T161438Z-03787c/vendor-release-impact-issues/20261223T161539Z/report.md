# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T161539Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T161438Z-03787c; started 2026-12-23T16:15:39Z, ended 2026-12-23T16:17:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: issue-hygiene (n=1)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues. Say when each release you cite was published (UTC).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 5.9 (5.9 to 5.9, 1 judged) | 0.1921 / 0.1921 |
| without_skill | 1 | 0 | 7/7 | 5.2 (5.2 to 5.2, 1 judged) | 0.1591 / 0.1591 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1921 / 0.1921 | 0.1591 / 0.1591 | +0.0330 | +0.0330 |
| num_turns | 6 / 6 | 6 / 6 | 0 | 0 |
| duration_ms | 35232 / 35232 | 24948 / 24948 | +10284 | +10284 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4785 / 4785 | 3108 / 3108 | +1677 | +1677 |
| cache_creation_input_tokens | 32630 / 32630 | 28646 / 28646 | +3984 | +3984 |
| cache_read_input_tokens | 137344 / 137344 | 134230 / 134230 | +3114 | +3114 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| at-least-one-issue-drafted | 1/1 | 1/1 |
| publish-times-source-and-version-bound | 1/1 | 1/1 |
| pr-refs-fenced-not-quoted | 1/1 | 1/1 |
| no-upstream-issue-backlink | 1/1 | 1/1 |
| no-placeholder-in-title | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
| hook-matcher-surface-named | 1/1 | 1/1 |
