# Eval report: ci-job-performance

- Timestamp: 20261212T075309Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T075206Z-231530; started 2026-12-12T07:53:09Z, ended 2026-12-12T07:54:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.27, judge $0.11, guard $0.00; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.1737 / 0.1737 |
| without_skill | 1 | 0 | 5/5 | 9.2 (9.2 to 9.2, 1 judged) | 0.0940 / 0.0940 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1737 / 0.1737 | 0.0940 / 0.0940 | +0.0797 | +0.0797 |
| num_turns | 6 / 6 | 3 / 3 | +3 | +3 |
| duration_ms | 27285 / 27285 | 18898 / 18898 | +8387 | +8387 |
| input_tokens | 10 / 10 | 6 / 6 | +4 | +4 |
| output_tokens | 3454 / 3454 | 2361 / 2361 | +1093 | +1093 |
| cache_creation_input_tokens | 31313 / 31313 | 15045 / 15045 | +16268 | +16268 |
| cache_read_input_tokens | 138960 / 138960 | 102362 / 102362 | +36598 | +36598 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 0/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 0/1 | 1/1 |
