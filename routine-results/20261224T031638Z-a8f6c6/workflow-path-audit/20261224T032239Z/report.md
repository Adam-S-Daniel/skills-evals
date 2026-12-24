# Eval report: workflow-path-audit

- Timestamp: 20261224T032239Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031638Z-a8f6c6; started 2026-12-24T03:22:39Z, ended 2026-12-24T03:24:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.38, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.97 over 2 call(s); agent $0.97, judge $0.00, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.08 to 0.08); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.97 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.4881 / 0.4881 |
| without_skill | 1 | 0 | 7/8 | skipped: the version with the skill passed more checks (8 of 8 vs 7 of 8) | 0.4837 / 0.4837 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4881 / 0.4881 | 0.4837 / 0.4837 | +0.0044 | +0.0044 |
| num_turns | 8 / 8 | 9 / 9 | -1 | -1 |
| duration_ms | 53426 / 53426 | 67094 / 67094 | -13668 | -13668 |
| input_tokens | 12 / 12 | 16 / 16 | -4 | -4 |
| output_tokens | 5752 / 5752 | 6296 / 6296 | -544 | -544 |
| cache_creation_input_tokens | 41571 / 41571 | 37486 / 37486 | +4085 | +4085 |
| cache_read_input_tokens | 202209 / 202209 | 288988 / 288988 | -86779 | -86779 |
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
| project-files-unchanged | 1/1 | 0/1 |
