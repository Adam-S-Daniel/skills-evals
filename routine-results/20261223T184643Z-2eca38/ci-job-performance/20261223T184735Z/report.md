# Eval report: ci-job-performance

- Timestamp: 20261223T184735Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T184643Z-2eca38; started 2026-12-23T18:47:35Z, ended 2026-12-23T18:49:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 4 call(s); agent $0.39, judge $0.11, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.2 (8.2 to 8.2, 1 judged) | 0.2173 / 0.2173 |
| without_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.1772 / 0.1772 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2173 / 0.2173 | 0.1772 / 0.1772 | +0.0400 | +0.0400 |
| num_turns | 7 / 7 | 8 / 8 | -1 | -1 |
| duration_ms | 44351 / 44351 | 55077 / 55077 | -10726 | -10726 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 6299 / 6299 | 7038 / 7038 | -739 | -739 |
| cache_creation_input_tokens | 33891 / 33891 | 19970 / 19970 | +13921 | +13921 |
| cache_read_input_tokens | 186815 / 186815 | 269332 / 269332 | -82517 | -82517 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
