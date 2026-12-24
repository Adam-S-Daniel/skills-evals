# Eval report: ci-job-performance

- Timestamp: 20261224T032202Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T032116Z-4f6a04; started 2026-12-24T03:22:02Z, ended 2026-12-24T03:25:16Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.38, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 4 call(s); agent $1.05, judge $0.23, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.04 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.6746 / 0.6746 |
| without_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.3705 / 0.3705 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6746 / 0.6746 | 0.3705 / 0.3705 | +0.3041 | +0.3041 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 87997 / 87997 | 83644 / 83644 | +4353 | +4353 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 5304 / 5304 | 7147 / 7147 | -1843 | -1843 |
| cache_creation_input_tokens | 37647 / 37647 | 23508 / 23508 | +14139 | +14139 |
| cache_read_input_tokens | 143990 / 143990 | 148809 / 148809 | -4819 | -4819 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
