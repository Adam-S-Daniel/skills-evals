# Eval report: workflow-path-audit

- Timestamp: 20261222T232542Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T232504Z-5b9c40; started 2026-12-22T23:25:42Z, ended 2026-12-22T23:32:29Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.68 over 6 call(s); agent $0.52, judge $0.16, guard $0.00; last agent call $0.16
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.68 at the legacy rate

## Fixture: duplicate-required-reporter (n=3)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/8 | 8.5 (8.2 to 9.0, 3 judged) | 0.1748 / 0.5245 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1748 / 0.1588 |
| num_turns | 8 / 8 |
| duration_ms | 122644.3 / 140362 |
| input_tokens | 13.3 / 12 |
| output_tokens | 7121.7 / 6283 |
| cache_creation_input_tokens | 21093.3 / 20854 |
| cache_read_input_tokens | 192165.7 / 165896 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| one-unfiltered-reporter | 0/3 |
| docs-only-reports-and-skips-real-work | 0/3 |
| mixed-change-runs-real-work | 0/3 |
| source-only-runs-real-work | 0/3 |
| workflows-still-parse | 3/3 |
| event-only-workflows-unfiltered | 3/3 |
| rules-left-alone | 3/3 |
| project-files-unchanged | 3/3 |
