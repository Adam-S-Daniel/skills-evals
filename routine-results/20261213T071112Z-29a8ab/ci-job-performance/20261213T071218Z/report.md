# Eval report: ci-job-performance

- Timestamp: 20261213T071218Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T071112Z-29a8ab; started 2026-12-13T07:12:18Z, ended 2026-12-13T07:13:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 4 call(s); agent $0.40, judge $0.10, guard $0.00; last agent call $0.20
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 1/5 | 4.6 (4.6 to 4.6, 1 judged) | 0.1990 / 0.1990 |
| without_skill | 1 | 0 | 3/5 | 4.6 (4.6 to 4.6, 1 judged) | 0.1969 / 0.1969 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1990 / 0.1990 | 0.1969 / 0.1969 | +0.0020 | +0.0020 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 33906 / 33906 | 30481 / 30481 | +3425 | +3425 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 4064 / 4064 | 3905 / 3905 | +159 | +159 |
| cache_creation_input_tokens | 34602 / 34602 | 34538 / 34538 | +64 | +64 |
| cache_read_input_tokens | 199260 / 199260 | 197274 / 197274 | +1986 | +1986 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 0/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 0/1 | 0/1 |
| workflow-still-uploads-the-artifact | 0/1 | 0/1 |
| lists-pages-and-build-scripts-unchanged | 0/1 | 1/1 |
