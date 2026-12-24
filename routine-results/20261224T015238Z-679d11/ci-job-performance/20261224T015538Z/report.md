# Eval report: ci-job-performance

- Timestamp: 20261224T015538Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T015238Z-679d11; started 2026-12-24T01:55:38Z, ended 2026-12-24T01:57:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 2 call(s); agent $0.40, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.40 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.2366 / 0.2366 |
| without_skill | 1 | 0 | 2/5 | skipped: the version with the skill passed more checks (5 of 5 vs 2 of 5) | 0.1663 / 0.1663 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2366 / 0.2366 | 0.1663 / 0.1663 | +0.0703 | +0.0703 |
| num_turns | 7 / 7 | 4 / 4 | +3 | +3 |
| duration_ms | 53727 / 53727 | 75056 / 75056 | -21329 | -21329 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 7750 / 7750 | 7536 / 7536 | +214 | +214 |
| cache_creation_input_tokens | 35099 / 35099 | 19014 / 19014 | +16085 | +16085 |
| cache_read_input_tokens | 186848 / 186848 | 148331 / 148331 | +38517 | +38517 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 0/1 |
| runner-image-pinned-by-digest | 1/1 | 0/1 |
| artifact-server-path-given | 1/1 | 0/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
