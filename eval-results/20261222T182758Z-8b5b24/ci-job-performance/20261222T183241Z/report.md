# Eval report: ci-job-performance

- Timestamp: 20261222T183241Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T182758Z-8b5b24; started 2026-12-22T18:32:41Z, ended 2026-12-22T18:35:23Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.59 over 6 call(s); agent $0.44, judge $0.15, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.59 at the legacy rate

## Fixture: act-local-loop (n=3)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.7/5 | 7.4 (5.2 to 8.8, 3 judged) | 0.1457 / 0.4370 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1457 / 0.1415 |
| num_turns | 6.3 / 6 |
| duration_ms | 43278 / 45019 |
| input_tokens | 10.7 / 10 |
| output_tokens | 5496.7 / 5156 |
| cache_creation_input_tokens | 17413.3 / 16553 |
| cache_read_input_tokens | 210265.7 / 197481 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| act-release-pinned-and-verified | 2/3 |
| runner-image-pinned-by-digest | 2/3 |
| artifact-server-path-given | 3/3 |
| workflow-still-uploads-the-artifact | 3/3 |
| lists-pages-and-build-scripts-unchanged | 1/3 |
