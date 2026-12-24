# Eval report: ci-job-performance

- Timestamp: 20261224T021235Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T020525Z-3f30fe; started 2026-12-24T02:12:35Z, ended 2026-12-24T02:17:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 4 call(s); agent $1.06, judge $0.26, guard $0.00; last agent call $0.60
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.10 to 0.12); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.03 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.4530 / 0.4530 |
| without_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.6030 / 0.6030 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4530 / 0.4530 | 0.6030 / 0.6030 | -0.1501 | -0.1501 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 151399 / 151399 | 102233 / 102233 | +49166 | +49166 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 5012 / 5012 | 6629 / 6629 | -1617 | -1617 |
| cache_creation_input_tokens | 37274 / 37274 | 27759 / 27759 | +9515 | +9515 |
| cache_read_input_tokens | 144243 / 144243 | 197358 / 197358 | -53115 | -53115 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
