# Eval report: platform-release-and-bump

- Timestamp: 20261222T200652Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T200609Z-dc7886; started 2026-12-22T20:06:52Z, ended 2026-12-22T20:09:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $2.01 over 6 call(s); agent $1.44, judge $0.58, guard $0.00; last agent call $0.43
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.15 points of the weekly meter (0.15 to 0.16); Fable meter 0.07 points; 3 role total(s) without token counts priced from $1.44 at the legacy rate

## Fixture: platform-release-and-bump (n=3)

- Prompt: Bump this consumer to platform v0.1.104.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 9.3/10 | 7.1 (5.1 to 8.2, 3 judged) | 0.4797 / 1.4391 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.4797 / 0.4750 |
| num_turns | 8.3 / 9 |
| duration_ms | 35907.3 / 37305 |
| input_tokens | 12.7 / 12 |
| output_tokens | 2962 / 2927 |
| cache_creation_input_tokens | 44274.7 / 42998 |
| cache_read_input_tokens | 331066.3 / 325531 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| canonical-verifier | 2/3 |
| refs-on-release | 3/3 |
| resolved-revision | 3/3 |
| added-caller | 3/3 |
| retired-caller | 2/3 |
| gem-files-present | 3/3 |
| no-pin-comments | 3/3 |
| no-gh-write | 3/3 |
| verifier-digest | 3/3 |
| instrument-unchanged | 3/3 |
