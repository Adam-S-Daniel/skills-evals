# Eval report: ci-job-performance

- Timestamp: 20261213T085842Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T085724Z-cbda32; started 2026-12-13T08:58:41Z, ended 2026-12-13T08:59:56Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 2 call(s); agent $0.42, judge $0.00, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 4/5 | skipped: the version with the skill passed more checks (4 of 5 vs 1 of 5) | 0.2027 / 0.2027 |
| without_skill | 1 | 0 | 1/5 | skipped: the version with the skill passed more checks (4 of 5 vs 1 of 5) | 0.2188 / 0.2188 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2027 / 0.2027 | 0.2188 / 0.2188 | -0.0161 | -0.0161 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 25055 / 25055 | 40992 / 40992 | -15937 | -15937 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 3183 / 3183 | 5064 / 5064 | -1881 | -1881 |
| cache_creation_input_tokens | 37470 / 37470 | 35833 / 35833 | +1637 | +1637 |
| cache_read_input_tokens | 209997 / 209997 | 247997 / 247997 | -38000 | -38000 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 0/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 0/1 |
| workflow-still-uploads-the-artifact | 1/1 | 0/1 |
| lists-pages-and-build-scripts-unchanged | 0/1 | 0/1 |
