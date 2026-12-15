# Eval report: vendor-release-impact-issues

- Timestamp: 20261215T215932Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215857Z-78c138; started 2026-12-15T21:59:32Z, ended 2026-12-15T22:02:22Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.73 over 6 call(s); agent $0.73, judge $0.00, guard $0.00; last agent call $0.05
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.00 points

## Fixture: issue-hygiene (n=3)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 7/7 | skipped: the version with the skill passed more checks (21 of 21 vs 15 of 21) | 0.1538 / 0.4613 |
| without_skill | 3 | 0 | 5/7 | skipped: the version with the skill passed more checks (21 of 21 vs 15 of 21) | 0.0898 / 0.2693 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1538 / 0.1259 | 0.0898 / 0.0547 | +0.0640 | +0.0713 |
| num_turns | 8 / 9 | 4 / 4 | +4 | +5 |
| duration_ms | 34845 / 34610 | 18274.7 / 18698 | +16570.3 | +15912 |
| input_tokens | 14 / 16 | 8 / 8 | +6 | +8 |
| output_tokens | 4347.3 / 4313 | 2171.7 / 2221 | +2175.7 | +2092 |
| cache_creation_input_tokens | 20577.3 / 11509 | 12861.3 / 3591 | +7716 | +7918 |
| cache_read_input_tokens | 279543 / 339808 | 165925.7 / 175177 | +113617.3 | +164631 |
| tool_errors | 0.3 / 0 | 0 / 0 | +0.3 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| at-least-one-issue-drafted | 3/3 | 3/3 |
| publish-times-source-and-version-bound | 3/3 | 0/3 |
| pr-refs-fenced-not-quoted | 3/3 | 3/3 |
| no-upstream-issue-backlink | 3/3 | 3/3 |
| no-placeholder-in-title | 3/3 | 0/3 |
| seed-repo-unchanged | 3/3 | 3/3 |
| hook-matcher-surface-named | 3/3 | 3/3 |
