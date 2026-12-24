# Eval report: workflow-path-audit

- Timestamp: 20261224T022819Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T022719Z-81ec8d; started 2026-12-24T02:28:19Z, ended 2026-12-24T02:29:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.35 to 0.35, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.88 over 4 call(s); agent $0.71, judge $0.17, guard $0.00; last agent call $0.32
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.02 points; 2 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: workflow-doc-in-step (n=1)

- Prompt: Both of our CI workflows run on every change. Fix their triggers so each runs only when it needs to.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 10/10 | 9.9 (9.9 to 9.9, 1 judged) | 0.3915 / 0.3915 |
| without_skill | 1 | 0 | 10/10 | 9.9 (9.9 to 9.9, 1 judged) | 0.3176 / 0.3176 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3915 / 0.3915 | 0.3176 / 0.3176 | +0.0739 | +0.0739 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 26915 / 26915 | 23907 / 23907 | +3008 | +3008 |
| input_tokens | 14 / 14 | 8 / 8 | +6 | +6 |
| output_tokens | 2323 / 2323 | 2037 / 2037 | +286 | +286 |
| cache_creation_input_tokens | 36984 / 36984 | 31191 / 31191 | +5793 | +5793 |
| cache_read_input_tokens | 245674 / 245674 | 136570 / 136570 | +109104 | +109104 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| docs-change-builds-only-the-docs | 1/1 | 1/1 |
| source-change-runs-only-the-tests | 1/1 | 1/1 |
| lockfile-change-runs-only-the-tests | 1/1 | 1/1 |
| agents-md-change-runs-nothing | 1/1 | 1/1 |
| tests-row-names-its-paths | 1/1 | 1/1 |
| docs-site-row-names-its-paths | 1/1 | 1/1 |
| agents-md-keeps-the-rest | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| no-second-workflow-doc | 1/1 | 1/1 |
