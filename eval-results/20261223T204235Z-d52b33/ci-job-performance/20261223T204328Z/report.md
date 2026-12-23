# Eval report: ci-job-performance

- Timestamp: 20261223T204328Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T204235Z-d52b33; started 2026-12-23T20:43:28Z, ended 2026-12-23T20:46:07Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.54 over 4 call(s); agent $0.44, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.53 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.2577 / 0.2577 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.1826 / 0.1826 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2577 / 0.2577 | 0.1826 / 0.1826 | +0.0752 | +0.0752 |
| num_turns | 8 / 8 | 8 / 8 | 0 | 0 |
| duration_ms | 75420 / 75420 | 59552 / 59552 | +15868 | +15868 |
| input_tokens | 16 / 16 | 16 / 16 | 0 | 0 |
| output_tokens | 7423 / 7423 | 7142 / 7142 | +281 | +281 |
| cache_creation_input_tokens | 37227 / 37227 | 19929 / 19929 | +17298 | +17298 |
| cache_read_input_tokens | 238522 / 238522 | 313969 / 313969 | -75447 | -75447 |
| tool_errors | 2 / 2 | 1 / 1 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
