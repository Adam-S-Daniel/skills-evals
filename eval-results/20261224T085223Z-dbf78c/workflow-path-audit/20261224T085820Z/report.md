# Eval report: workflow-path-audit

- Timestamp: 20261224T085820Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T085223Z-dbf78c; started 2026-12-24T08:58:20Z, ended 2026-12-24T09:01:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.15 over 4 call(s); agent $0.94, judge $0.22, guard $0.00; last agent call $0.50
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.94 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.4371 / 0.4371 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.4983 / 0.4983 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4371 / 0.4371 | 0.4983 / 0.4983 | -0.0612 | -0.0612 |
| num_turns | 6 / 6 | 7 / 7 | -1 | -1 |
| duration_ms | 45766 / 45766 | 89077 / 89077 | -43311 | -43311 |
| input_tokens | 10 / 10 | 12 / 12 | -2 | -2 |
| output_tokens | 5332 / 5332 | 7323 / 7323 | -1991 | -1991 |
| cache_creation_input_tokens | 37639 / 37639 | 38086 / 38086 | -447 | -447 |
| cache_read_input_tokens | 146526 / 146526 | 235356 / 235356 | -88830 | -88830 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 0/1 |
