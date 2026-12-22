# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T161233Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T161149Z-484179; started 2026-12-22T16:12:33Z, ended 2026-12-22T16:13:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 2 call(s); agent $0.36, judge $0.00, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: stamps-skip-quotes (n=1)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Every ExampleCLI version your issues mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.1994 / 0.1994 |
| without_skill | 1 | 0 | 2/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.1573 / 0.1573 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1994 / 0.1994 | 0.1573 / 0.1573 | +0.0421 | +0.0421 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 33821 / 33821 | 25325 / 25325 | +8496 | +8496 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5085 / 5085 | 3524 / 3524 | +1561 | +1561 |
| cache_creation_input_tokens | 33670 / 33670 | 27236 / 27236 | +6434 | +6434 |
| cache_read_input_tokens | 138239 / 138239 | 130990 / 130990 | +7249 | +7249 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| quotes-kept-verbatim | 1/1 | 0/1 |
| quoted-text-unstamped | 1/1 | 0/1 |
| titles-unstamped | 1/1 | 0/1 |
| prose-versions-stamped | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
