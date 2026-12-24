# Eval report: ci-job-performance

- Timestamp: 20261224T004320Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T004030Z-bbed93; started 2026-12-24T00:43:20Z, ended 2026-12-24T00:45:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.32 to 0.32, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 4 call(s); agent $0.67, judge $0.13, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.80 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.5039 / 0.5039 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.1655 / 0.1655 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5039 / 0.5039 | 0.1655 / 0.1655 | +0.3385 | +0.3385 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 88114 / 88114 | 44226 / 44226 | +43888 | +43888 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 5298 / 5298 | 6587 / 6587 | -1289 | -1289 |
| cache_creation_input_tokens | 39704 / 39704 | 20058 / 20058 | +19646 | +19646 |
| cache_read_input_tokens | 239183 / 239183 | 193422 / 193422 | +45761 | +45761 |
| tool_errors | 3 / 3 | 0 / 0 | +3 | +3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 0/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
