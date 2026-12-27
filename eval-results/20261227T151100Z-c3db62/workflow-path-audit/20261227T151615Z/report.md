# Eval report: workflow-path-audit

- Timestamp: 20261227T151615Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T151100Z-c3db62; started 2026-12-27T15:16:15Z, ended 2026-12-27T15:19:14Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.79 over 4 call(s); agent $0.68, judge $0.11, guard $0.00; last agent call $0.44
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.79 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 7.6 (7.6 to 7.6, 1 judged) | 0.2385 / 0.2385 |
| without_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.4394 / 0.4394 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2385 / 0.2385 | 0.4394 / 0.4394 | -0.2008 | -0.2008 |
| num_turns | 7 / 7 | 22 / 22 | -15 | -15 |
| duration_ms | 50335 / 50335 | 107654 / 107654 | -57319 | -57319 |
| input_tokens | 14 / 14 | 38 / 38 | -24 | -24 |
| output_tokens | 6453 / 6453 | 12060 / 12060 | -5607 | -5607 |
| cache_creation_input_tokens | 36498 / 36498 | 56569 / 56569 | -20071 | -20071 |
| cache_read_input_tokens | 279791 / 279791 | 924081 / 924081 | -644290 | -644290 |
| tool_errors | 1 / 1 | 2 / 2 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 1/1 |
