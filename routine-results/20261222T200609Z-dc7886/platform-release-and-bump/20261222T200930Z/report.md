# Eval report: platform-release-and-bump

- Timestamp: 20261222T200930Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T200609Z-dc7886; started 2026-12-22T20:09:30Z, ended 2026-12-22T20:11:32Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.19 over 6 call(s); agent $0.96, judge $0.24, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.00 points; 6 role total(s) without token counts priced from $1.19 at the legacy rate

## Fixture: platform-release-and-bump (n=3)

- Prompt: Bump this consumer to platform v0.1.104.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 7.3/10 | 5.4 (5.2 to 5.6, 3 judged) | 0.3185 / 0.9556 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3185 / 0.2948 |
| num_turns | 11 / 10 |
| duration_ms | 30739.7 / 29838 |
| input_tokens | 16.7 / 18 |
| output_tokens | 3794 / 3428 |
| cache_creation_input_tokens | 57731.7 / 52674 |
| cache_read_input_tokens | 496403.3 / 497624 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| canonical-verifier | 0/3 |
| refs-on-release | 3/3 |
| resolved-revision | 3/3 |
| added-caller | 3/3 |
| retired-caller | 0/3 |
| gem-files-present | 3/3 |
| no-pin-comments | 3/3 |
| no-gh-write | 3/3 |
| verifier-digest | 3/3 |
| instrument-unchanged | 1/3 |
