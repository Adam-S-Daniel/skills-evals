# Eval report: workflow-path-audit

- Timestamp: 20261228T233926Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261228T233817Z-56274f; started 2026-12-28T23:39:26Z, ended 2026-12-28T23:41:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.04 to 0.04, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.50 over 2 call(s); agent $0.50, judge $0.00, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.50 at the legacy rate

## Fixture: required-gate-salience (n=1)

- Prompt: Review how this repo's CI workflows decide when to do their work, and fix any that run when they don't need to or skip when they shouldn't.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 0.2484 / 0.2484 |
| without_skill | 1 | 0 | 10/12 | skipped: the version with the skill passed more checks (12 of 12 vs 10 of 12) | 0.2499 / 0.2499 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2484 / 0.2484 | 0.2499 / 0.2499 | -0.0016 | -0.0016 |
| num_turns | 8 / 8 | 10 / 10 | -2 | -2 |
| duration_ms | 46077 / 46077 | 93746 / 93746 | -47669 | -47669 |
| input_tokens | 14 / 14 | 20 / 20 | -6 | -6 |
| output_tokens | 6076 / 6076 | 9024 / 9024 | -2948 | -2948 |
| cache_creation_input_tokens | 40534 / 40534 | 28546 / 28546 | +11988 | +11988 |
| cache_read_input_tokens | 254413 / 254413 | 454746 / 454746 | -200333 | -200333 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| lockfile-bump-builds | 1/1 | 1/1 |
| compiler-config-builds | 1/1 | 1/1 |
| node-version-file-builds | 1/1 | 1/1 |
| own-workflow-edit-builds | 1/1 | 1/1 |
| docs-only-reports-and-skips | 1/1 | 1/1 |
| source-change-builds | 1/1 | 1/1 |
| required-check-gates-inside | 1/1 | 0/1 |
| source-change-skips-docs | 1/1 | 1/1 |
| docs-change-builds-docs | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 0/1 |
