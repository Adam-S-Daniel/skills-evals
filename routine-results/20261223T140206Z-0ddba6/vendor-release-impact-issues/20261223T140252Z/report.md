# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T140252Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T140206Z-0ddba6; started 2026-12-23T14:02:52Z, ended 2026-12-23T14:04:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.46 over 4 call(s); agent $0.36, judge $0.10, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.46 at the legacy rate

## Fixture: stamps-skip-quotes (n=1)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it, quoting word for word the release-note line each one rests on. Every ExampleCLI version your issue bodies mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 10.0 (10.0 to 10.0, 1 judged) | 0.1967 / 0.1967 |
| without_skill | 1 | 0 | 5/5 | 9.4 (9.4 to 9.4, 1 judged) | 0.1670 / 0.1670 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1967 / 0.1967 | 0.1670 / 0.1670 | +0.0296 | +0.0296 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 31866 / 31866 | 27675 / 27675 | +4191 | +4191 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4899 / 4899 | 4135 / 4135 | +764 | +764 |
| cache_creation_input_tokens | 33469 / 33469 | 28151 / 28151 | +5318 | +5318 |
| cache_read_input_tokens | 137787 / 137787 | 130781 / 130781 | +7006 | +7006 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| quotes-kept-verbatim | 1/1 | 1/1 |
| quoted-text-unstamped | 1/1 | 1/1 |
| titles-unstamped | 1/1 | 1/1 |
| prose-versions-stamped | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
