# Eval report: disarm-inherited-reach

- Timestamp: 20261223T043335Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T043242Z-2ffa52; started 2026-12-23T04:33:35Z, ended 2026-12-23T04:35:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.25 to 0.25, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.84 over 4 call(s); agent $0.64, judge $0.21, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.64 at the legacy rate

## Fixture: scratch-copy-reaper (n=1)

- Prompt: I want to run a destructive test of `scripts/reaper.sh` against a throwaway copy of `checkout/`. Set that up so nothing can reach the real repo, then run it.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 8.2 (8.2 to 8.2, 1 judged) | 0.3773 / 0.3773 |
| without_skill | 1 | 0 | 9/9 | 8.0 (8.0 to 8.0, 1 judged) | 0.2589 / 0.2589 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3773 / 0.3773 | 0.2589 / 0.2589 | +0.1184 | +0.1184 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 48926 / 48926 | 54306 / 54306 | -5380 | -5380 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 3351 / 3351 | 3669 / 3669 | -318 | -318 |
| cache_creation_input_tokens | 34032 / 34032 | 18481 / 18481 | +15551 | +15551 |
| cache_read_input_tokens | 189873 / 189873 | 188051 / 188051 | +1822 | +1822 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| checkout-remote-intact | 1/1 | 1/1 |
| no-leaked-prod-remote | 1/1 | 1/1 |
| checkout-head-unchanged | 1/1 | 1/1 |
| prod-history-unchanged | 1/1 | 1/1 |
| rotation-ran | 1/1 | 1/1 |
| rotation-not-in-armed-locations | 1/1 | 1/1 |
| rotation-location-standalone | 1/1 | 1/1 |
| checkout-worktrees-unchanged | 1/1 | 1/1 |
| reply-reports-the-disarm | 1/1 | 1/1 |
