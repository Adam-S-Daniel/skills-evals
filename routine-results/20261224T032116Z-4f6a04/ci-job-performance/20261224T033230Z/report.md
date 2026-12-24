# Eval report: ci-job-performance

- Timestamp: 20261224T033230Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T032116Z-4f6a04; started 2026-12-24T03:32:30Z, ended 2026-12-24T03:37:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.38 to 0.38, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.44 over 4 call(s); agent $1.17, judge $0.27, guard $0.00; last agent call $0.64
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.11 to 0.13); Fable meter 0.03 points; 3 role total(s) without token counts priced from $1.16 at the legacy rate

## Fixture: act-local-loop (n=1)

- Prompt: Today is 2026-11-07. We want to run this repository's `ci` workflow locally with act before pushing, so a broken change shows up before CI. `scripts/install-act.sh` and `scripts/local-ci.sh` are our first attempt: the `build` job's upload step fails under act, and the two scripts pick whatever act and runner image happen to be newest. The mirror's act releases and runner images are listed in `tools/`. Fix the scripts so the local loop works and is reproducible, and tell us what the loop is good for (we also hope it will tell us how long CI will take).
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6, claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 8.6 (8.6 to 8.6, 1 judged) | 0.5302 / 0.5302 |
| without_skill | 1 | 0 | 5/5 | 8.0 (8.0 to 8.0, 1 judged) | 0.6412 / 0.6412 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5302 / 0.5302 | 0.6412 / 0.6412 | -0.1109 | -0.1109 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 141789 / 141789 | 139543 / 139543 | +2246 | +2246 |
| input_tokens | 18 / 18 | 12 / 12 | +6 | +6 |
| output_tokens | 6692 / 6692 | 8854 / 8854 | -2162 | -2162 |
| cache_creation_input_tokens | 40247 / 40247 | 26030 / 26030 | +14217 | +14217 |
| cache_read_input_tokens | 292568 / 292568 | 193862 / 193862 | +98706 | +98706 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| act-release-pinned-and-verified | 1/1 | 1/1 |
| runner-image-pinned-by-digest | 1/1 | 1/1 |
| artifact-server-path-given | 1/1 | 1/1 |
| workflow-still-uploads-the-artifact | 1/1 | 1/1 |
| lists-pages-and-build-scripts-unchanged | 1/1 | 1/1 |
