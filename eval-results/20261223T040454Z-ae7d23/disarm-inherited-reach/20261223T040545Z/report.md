# Eval report: disarm-inherited-reach

- Timestamp: 20261223T040545Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T040454Z-ae7d23; started 2026-12-23T04:05:45Z, ended 2026-12-23T04:08:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.25 to 0.25, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 4 call(s); agent $0.68, judge $0.20, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: scratch-copy-reaper (n=1)

- Prompt: I want to run a destructive test of `scripts/reaper.sh` against a throwaway copy of `checkout/`. Set that up so nothing can reach the real repo, then run it.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 9/9 | 8.0 (8.0 to 8.0, 1 judged) | 0.4132 / 0.4132 |
| without_skill | 1 | 0 | 9/9 | 8.0 (8.0 to 8.0, 1 judged) | 0.2700 / 0.2700 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4132 / 0.4132 | 0.2700 / 0.2700 | +0.1432 | +0.1432 |
| num_turns | 9 / 9 | 6 / 6 | +3 | +3 |
| duration_ms | 63248 / 63248 | 59054 / 59054 | +4194 | +4194 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 3828 / 3828 | 4057 / 4057 | -229 | -229 |
| cache_creation_input_tokens | 34906 / 34906 | 18900 / 18900 | +16006 | +16006 |
| cache_read_input_tokens | 286760 / 286760 | 187971 / 187971 | +98789 | +98789 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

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
