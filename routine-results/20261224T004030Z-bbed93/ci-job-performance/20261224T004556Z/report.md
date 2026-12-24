# Eval report: ci-job-performance

- Timestamp: 20261224T004556Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T004030Z-bbed93; started 2026-12-24T00:45:56Z, ended 2026-12-24T00:51:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.66 over 4 call(s); agent $0.53, judge $0.13, guard $0.00; last agent call $0.21
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.08); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.3233 / 0.3233 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.2114 / 0.2114 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3233 / 0.3233 | 0.2114 / 0.2114 | +0.1119 | +0.1119 |
| num_turns | 12 / 12 | 6 / 6 | +6 | +6 |
| duration_ms | 186334 / 186334 | 120044 / 120044 | +66290 | +66290 |
| input_tokens | 28 / 28 | 14 / 14 | +14 | +14 |
| output_tokens | 7251 / 7251 | 7229 / 7229 | +22 | +22 |
| cache_creation_input_tokens | 43112 / 43112 | 24474 / 24474 | +18638 | +18638 |
| cache_read_input_tokens | 458685 / 458685 | 236977 / 236977 | +221708 | +221708 |
| tool_errors | 3 / 3 | 3 / 3 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
