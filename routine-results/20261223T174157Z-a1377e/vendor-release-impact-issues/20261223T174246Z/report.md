# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T174246Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T174157Z-a1377e; started 2026-12-23T17:42:46Z, ended 2026-12-23T17:44:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.34, judge $0.09, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: stamps-skip-quotes (n=1)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it, quoting word for word the release-note line each one rests on. Every ExampleCLI version your issue bodies mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.1867 / 0.1867 |
| without_skill | 1 | 0 | 5/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.1564 / 0.1564 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1867 / 0.1867 | 0.1564 / 0.1564 | +0.0303 | +0.0303 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 30833 / 30833 | 24770 / 24770 | +6063 | +6063 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4284 / 4284 | 3544 / 3544 | +740 | +740 |
| cache_creation_input_tokens | 32531 / 32531 | 26998 / 26998 | +5533 | +5533 |
| cache_read_input_tokens | 137329 / 137329 | 129732 / 129732 | +7597 | +7597 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| quotes-kept-verbatim | 1/1 | 1/1 |
| quoted-text-unstamped | 1/1 | 1/1 |
| titles-unstamped | 1/1 | 1/1 |
| prose-versions-stamped | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
