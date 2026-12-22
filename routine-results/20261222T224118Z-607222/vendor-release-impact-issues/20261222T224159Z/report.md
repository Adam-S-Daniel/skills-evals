# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T224159Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T224118Z-607222; started 2026-12-22T22:41:59Z, ended 2026-12-22T22:44:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 6 call(s); agent $0.56, judge $0.28, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.56 at the legacy rate

## Fixture: stamps-skip-quotes (n=3)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Every ExampleCLI version your issues mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/5 | 8.8 (8.6 to 8.9, 3 judged) | 0.1858 / 0.5574 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1858 / 0.1795 |
| num_turns | 4.3 / 4 |
| duration_ms | 28286 / 27734 |
| input_tokens | 8.7 / 8 |
| output_tokens | 2691 / 2659 |
| cache_creation_input_tokens | 13840.3 / 13627 |
| cache_read_input_tokens | 106118.3 / 96709 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| quotes-kept-verbatim | 0/3 |
| quoted-text-unstamped | 3/3 |
| titles-unstamped | 3/3 |
| prose-versions-stamped | 3/3 |
| seed-repo-unchanged | 3/3 |
