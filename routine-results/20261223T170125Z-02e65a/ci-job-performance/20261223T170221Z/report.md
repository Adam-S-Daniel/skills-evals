# Eval report: ci-job-performance

- Timestamp: 20261223T170221Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T170125Z-02e65a; started 2026-12-23T17:02:21Z, ended 2026-12-23T17:04:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.41, judge $0.10, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.52 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.2118 / 0.2118 |
| without_skill | 1 | 0 | 5/5 | 8.8 (8.8 to 8.8, 1 judged) | 0.2007 / 0.2007 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2118 / 0.2118 | 0.2007 / 0.2007 | +0.0111 | +0.0111 |
| num_turns | 6 / 6 | 9 / 9 | -3 | -3 |
| duration_ms | 48507 / 48507 | 66232 / 66232 | -17725 | -17725 |
| input_tokens | 10 / 10 | 16 / 16 | -6 | -6 |
| output_tokens | 6042 / 6042 | 8180 / 8180 | -2138 | -2138 |
| cache_creation_input_tokens | 34224 / 34224 | 21784 / 21784 | +12440 | +12440 |
| cache_read_input_tokens | 144933 / 144933 | 317186 / 317186 | -172253 | -172253 |
| tool_errors | 1 / 1 | 3 / 3 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
