# Eval report: ci-job-performance

- Timestamp: 20261222T182833Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T182758Z-8b5b24; started 2026-12-22T18:28:33Z, ended 2026-12-22T18:32:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 6 call(s); agent $0.95, judge $0.33, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.09 to 0.10); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.95 at the legacy rate

## Fixture: act-local-loop (n=3)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 2/5 | 7.1 (5.2 to 8.2, 3 judged) | 0.3180 / 0.9540 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3180 / 0.3164 |
| num_turns | 5.3 / 5 |
| duration_ms | 70680.3 / 73223 |
| input_tokens | 9.3 / 10 |
| output_tokens | 6377.7 / 6533 |
| cache_creation_input_tokens | 19197 / 19379 |
| cache_read_input_tokens | 184157.3 / 196123 |
| tool_errors | 1.3 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| act-release-pinned-and-verified | 0/3 |
| runner-image-pinned-by-digest | 0/3 |
| artifact-server-path-given | 3/3 |
| workflow-still-uploads-the-artifact | 3/3 |
| lists-pages-and-build-scripts-unchanged | 0/3 |
