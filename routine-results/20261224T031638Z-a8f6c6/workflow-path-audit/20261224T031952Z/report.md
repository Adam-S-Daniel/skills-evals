# Eval report: workflow-path-audit

- Timestamp: 20261224T031952Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T031638Z-a8f6c6; started 2026-12-24T03:19:52Z, ended 2026-12-24T03:22:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.37 to 0.37, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.61 over 4 call(s); agent $0.51, judge $0.10, guard $0.00; last agent call $0.29
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/8 | 7.6 (7.6 to 7.6, 1 judged) | 0.2228 / 0.2228 |
| without_skill | 1 | 0 | 7/8 | 7.4 (7.4 to 7.4, 1 judged) | 0.2875 / 0.2875 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2228 / 0.2228 | 0.2875 / 0.2875 | -0.0646 | -0.0646 |
| num_turns | 7 / 7 | 12 / 12 | -5 | -5 |
| duration_ms | 57955 / 57955 | 82237 / 82237 | -24282 | -24282 |
| input_tokens | 14 / 14 | 22 / 22 | -8 | -8 |
| output_tokens | 6127 / 6127 | 9181 / 9181 | -3054 | -3054 |
| cache_creation_input_tokens | 33511 / 33511 | 36929 / 36929 | -3418 | -3418 |
| cache_read_input_tokens | 275052 / 275052 | 478941 / 478941 | -203889 | -203889 |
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
| project-files-unchanged | 0/1 | 0/1 |
