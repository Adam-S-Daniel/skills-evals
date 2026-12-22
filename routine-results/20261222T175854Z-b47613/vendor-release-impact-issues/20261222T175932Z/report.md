# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T175932Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T175854Z-b47613; started 2026-12-22T17:59:32Z, ended 2026-12-22T18:01:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.44 over 6 call(s); agent $0.31, judge $0.14, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.44 at the legacy rate

## Fixture: stamps-skip-quotes (n=3)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Every ExampleCLI version your issues mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/5 | 7.4 (4.6 to 8.9, 3 judged) | 0.1022 / 0.3066 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1022 / 0.1008 |
| num_turns | 4 / 4 |
| duration_ms | 19037.7 / 18815 |
| input_tokens | 8 / 8 |
| output_tokens | 2798 / 2772 |
| cache_creation_input_tokens | 14786.7 / 14602 |
| cache_read_input_tokens | 150693.7 / 150109 |
| tool_errors | 1 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| quotes-kept-verbatim | 0/3 |
| quoted-text-unstamped | 3/3 |
| titles-unstamped | 2/3 |
| prose-versions-stamped | 3/3 |
| seed-repo-unchanged | 3/3 |
