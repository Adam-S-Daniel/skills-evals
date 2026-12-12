# Eval report: ci-job-performance

- Timestamp: 20261212T100825Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T100717Z-020048; started 2026-12-12T10:08:25Z, ended 2026-12-12T10:09:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.30 over 2 call(s); agent $0.30, judge $0.00, guard $0.00; last agent call $0.15
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.03); Fable meter 0.00 points

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.1545 / 0.1545 |
| without_skill | 1 | 0 | 3/5 | skipped: the version with the skill passed more checks (5 of 5 vs 3 of 5) | 0.1464 / 0.1464 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1545 / 0.1545 | 0.1464 / 0.1464 | +0.0081 | +0.0081 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 20737 / 20737 | 45610 / 45610 | -24873 | -24873 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 2461 / 2461 | 5571 / 5571 | -3110 | -3110 |
| cache_creation_input_tokens | 29066 / 29066 | 18129 / 18129 | +10937 | +10937 |
| cache_read_input_tokens | 136335 / 136335 | 181764 / 181764 | -45429 | -45429 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 0/1 |
| runner-image-pinned-by-digest | 1/1 | 0/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
