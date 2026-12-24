# Eval report: ci-job-performance

- Timestamp: 20261224T020629Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T020525Z-3f30fe; started 2026-12-24T02:06:29Z, ended 2026-12-24T02:10:04Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.66 over 4 call(s); agent $1.40, judge $0.27, guard $0.00; last agent call $0.63
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.13 to 0.13); Fable meter 0.03 points; 4 role total(s) without token counts priced from $1.40 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.7683 / 0.7683 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.6269 / 0.6269 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.7683 / 0.7683 | 0.6269 / 0.6269 | +0.1414 | +0.1414 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 79623 / 79623 | 111438 / 111438 | -31815 | -31815 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5210 / 5210 | 7481 / 7481 | -2271 | -2271 |
| cache_creation_input_tokens | 51506 / 51506 | 26171 / 26171 | +25335 | +25335 |
| cache_read_input_tokens | 129423 / 129423 | 193238 / 193238 | -63815 | -63815 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
