# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T122059Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121429Z-c2c057; started 2026-12-24T12:20:59Z, ended 2026-12-24T12:23:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 2 call(s); agent $0.85, judge $0.00, guard $0.00; last agent call $0.51
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.84 at the legacy rate

## Fixture: pages-temp-repo-commit (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.3389 / 0.3389 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (7 of 7 vs 5 of 7) | 0.5085 / 0.5085 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3389 / 0.3389 | 0.5085 / 0.5085 | -0.1696 | -0.1696 |
| num_turns | 5 / 5 | 8 / 8 | -3 | -3 |
| duration_ms | 34681 / 34681 | 122498 / 122498 | -87817 | -87817 |
| input_tokens | 8 / 8 | 20 / 20 | -12 | -12 |
| output_tokens | 3733 / 3733 | 9053 / 9053 | -5320 | -5320 |
| cache_creation_input_tokens | 30684 / 30684 | 32269 / 32269 | -1585 | -1585 |
| cache_read_input_tokens | 93680 / 93680 | 300416 / 300416 | -206736 | -206736 |
| tool_errors | 1 / 1 | 4 / 4 | -3 | -3 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | 1/1 |
| workflow-file-present | 1/1 | 1/1 |
| fresh-runner | 1/1 | 0/1 |
| signing-on-runner | 1/1 | 0/1 |
| developer-config-untouched | 1/1 | 1/1 |
| build-failure-still-fails | 1/1 | 1/1 |
| docs-untouched | 1/1 | 1/1 |
