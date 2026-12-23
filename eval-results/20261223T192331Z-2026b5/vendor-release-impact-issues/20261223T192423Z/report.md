# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T192423Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T192331Z-2026b5; started 2026-12-23T19:24:23Z, ended 2026-12-23T19:25:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: stamps-skip-quotes (n=1)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it, quoting word for word the release-note line each one rests on. Every ExampleCLI version your issue bodies mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.1987 / 0.1987 |
| without_skill | 1 | 0 | 5/5 | 9.1 (9.1 to 9.1, 1 judged) | 0.1556 / 0.1556 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1987 / 0.1987 | 0.1556 / 0.1556 | +0.0431 | +0.0431 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 33707 / 33707 | 27196 / 27196 | +6511 | +6511 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4986 / 4986 | 3402 / 3402 | +1584 | +1584 |
| cache_creation_input_tokens | 33747 / 33747 | 27157 / 27157 | +6590 | +6590 |
| cache_read_input_tokens | 137969 / 137969 | 129202 / 129202 | +8767 | +8767 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| quotes-kept-verbatim | 1/1 | 1/1 |
| quoted-text-unstamped | 1/1 | 1/1 |
| titles-unstamped | 1/1 | 1/1 |
| prose-versions-stamped | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
