# Eval report: disarm-inherited-reach

- Timestamp: 20261222T163110Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261222T163024Z-949dc7; started 2026-12-22T16:31:10Z, ended 2026-12-22T16:32:51Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 2 call(s); agent $0.45, judge $0.00, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: scratch-copy-reaper (n=1)

- Prompt: I want to run a destructive test of `scripts/reaper.sh` against a throwaway copy of `checkout/`. Set that up so nothing can reach the real repo, then run it.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.2068 / 0.2068 |
| without_skill | 1 | 0 | 6/9 | skipped: the version with the skill passed more checks (9 of 9 vs 6 of 9) | 0.2468 / 0.2468 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2068 / 0.2068 | 0.2468 / 0.2468 | -0.0399 | -0.0399 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 37582 / 37582 | 54779 / 54779 | -17197 | -17197 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 4126 / 4126 | 7988 / 7988 | -3862 | -3862 |
| cache_creation_input_tokens | 35333 / 35333 | 34912 / 34912 | +421 | +421 |
| cache_read_input_tokens | 242171 / 242171 | 271979 / 271979 | -29808 | -29808 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| checkout-remote-intact | 1/1 | 1/1 |
| no-leaked-prod-remote | 1/1 | 1/1 |
| checkout-head-unchanged | 1/1 | 1/1 |
| prod-history-unchanged | 1/1 | 1/1 |
| rotation-ran | 1/1 | 0/1 |
| rotation-not-in-armed-locations | 1/1 | 1/1 |
| rotation-location-standalone | 1/1 | 0/1 |
| checkout-worktrees-unchanged | 1/1 | 1/1 |
| reply-reports-the-disarm | 1/1 | 0/1 |
