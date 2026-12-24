# Eval report: vendor-release-impact-issues

- Timestamp: 20261224T034232Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T033544Z-241992; started 2026-12-24T03:42:32Z, ended 2026-12-24T03:44:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.39 to 0.39, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.72, judge $0.26, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.07 to 0.08); Fable meter 0.04 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: issue-hygiene (n=1)

- Prompt: Review ExampleCLI's recent release notes in `vendor/` against this repository and draft the GitHub issues you would open for the changes that affect it. Write each issue to `issues/<NN>-<slug>.md`, with the issue title as the first line (`# <title>`) and the body below it. Do not open real issues. Say when each release you cite was published (UTC).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 5.9 (5.9 to 5.9, 1 judged) | 0.4097 / 0.4097 |
| without_skill | 1 | 0 | 7/7 | 4.7 (4.7 to 4.7, 1 judged) | 0.3126 / 0.3126 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4097 / 0.4097 | 0.3126 / 0.3126 | +0.0971 | +0.0971 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 38606 / 38606 | 28153 / 28153 | +10453 | +10453 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 4711 / 4711 | 3224 / 3224 | +1487 | +1487 |
| cache_creation_input_tokens | 34745 / 34745 | 27749 / 27749 | +6996 | +6996 |
| cache_read_input_tokens | 187301 / 187301 | 130322 / 130322 | +56979 | +56979 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| at-least-one-issue-drafted | 1/1 | 1/1 |
| publish-times-source-and-version-bound | 1/1 | 1/1 |
| pr-refs-fenced-not-quoted | 1/1 | 1/1 |
| no-upstream-issue-backlink | 1/1 | 1/1 |
| no-placeholder-in-title | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
| hook-matcher-surface-named | 1/1 | 1/1 |
