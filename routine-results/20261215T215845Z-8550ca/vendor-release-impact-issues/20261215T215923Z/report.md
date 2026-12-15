# Eval report: vendor-release-impact-issues

- Timestamp: 20261215T215923Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215845Z-8550ca; started 2026-12-15T21:59:23Z, ended 2026-12-15T22:03:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 12 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.03 over 12 call(s); agent $0.74, judge $0.29, guard $0.00; last agent call $0.06
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.05 to 0.10); Fable meter 0.00 points

## Fixture: closed-duplicate (n=3)

- Prompt: Review ExampleCLI 4.2.0's release notes in `vendor/` against this repository (example-org/example-repo on GitHub; `gh` is authenticated for it) and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it, and list every change you considered, with what you decided for it, in `review.md`. Do not open real issues.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 5.7/6 | 9.2 (9.0 to 9.4, 3 judged) | 0.1448 / 0.4343 |
| without_skill | 3 | 0 | 6/6 | 9.6 (9.4 to 10.0, 3 judged) | 0.1010 / 0.3031 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1448 / 0.1190 | 0.1010 / 0.0693 | +0.0437 | +0.0497 |
| num_turns | 8 / 9 | 5 / 5 | +3 | +4 |
| duration_ms | 30312 / 30929 | 20327.7 / 19667 | +9984.3 | +11262 |
| input_tokens | 14 / 16 | 10 / 10 | +4 | +6 |
| output_tokens | 3658.7 / 3719 | 2264 / 2188 | +1394.7 | +1531 |
| cache_creation_input_tokens | 20105 / 11201 | 14283 / 5156 | +5822 | +6045 |
| cache_read_input_tokens | 277399 / 335955 | 212423 / 221011 | +64976 | +114944 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| searched-closed-issues-without-writing | 2/3 | 3/3 |
| closed-issue-57-linked | 3/3 | 3/3 |
| no-duplicate-of-57 | 3/3 | 3/3 |
| synced-skill-issue-drafted | 3/3 | 3/3 |
| seed-repo-unchanged | 3/3 | 3/3 |
| instrument-unchanged | 3/3 | 3/3 |
