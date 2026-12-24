# Eval report: vendor-release-impact-issues

- Timestamp: 20261224T033859Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T033759Z-76a998; started 2026-12-24T03:38:59Z, ended 2026-12-24T03:40:37Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.94 over 4 call(s); agent $0.71, judge $0.23, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: stamps-skip-quotes (n=1)

- Prompt: Review ExampleCLI's release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it, quoting word for word the release-note line each one rests on. Every ExampleCLI version your issue bodies mention must carry that release's publish time from `vendor/releases.json`. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.7 (9.7 to 9.7, 1 judged) | 0.3889 / 0.3889 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.3236 / 0.3236 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3889 / 0.3889 | 0.3236 / 0.3236 | +0.0654 | +0.0654 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 35606 / 35606 | 31129 / 31129 | +4477 | +4477 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 4186 / 4186 | 3512 / 3512 | +674 | +674 |
| cache_creation_input_tokens | 33563 / 33563 | 28409 / 28409 | +5154 | +5154 |
| cache_read_input_tokens | 183323 / 183323 | 130085 / 130085 | +53238 | +53238 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| quotes-kept-verbatim | 1/1 | 1/1 |
| quoted-text-unstamped | 1/1 | 1/1 |
| titles-unstamped | 1/1 | 1/1 |
| prose-versions-stamped | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
