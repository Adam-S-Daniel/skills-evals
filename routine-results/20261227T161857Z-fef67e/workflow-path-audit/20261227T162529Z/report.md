# Eval report: workflow-path-audit

- Timestamp: 20261227T162529Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T161857Z-fef67e; started 2026-12-27T16:25:29Z, ended 2026-12-27T16:28:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.16 over 4 call(s); agent $0.94, judge $0.22, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.09); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.94 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4556 / 0.4556 |
| without_skill | 1 | 0 | 8/8 | 9.0 (9.0 to 9.0, 1 judged) | 0.4824 / 0.4824 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4556 / 0.4556 | 0.4824 / 0.4824 | -0.0268 | -0.0268 |
| num_turns | 7 / 7 | 7 / 7 | 0 | 0 |
| duration_ms | 55625 / 55625 | 81996 / 81996 | -26371 | -26371 |
| input_tokens | 12 / 12 | 12 / 12 | 0 | 0 |
| output_tokens | 5387 / 5387 | 6728 / 6728 | -1341 | -1341 |
| cache_creation_input_tokens | 38504 / 38504 | 37662 / 37662 | +842 | +842 |
| cache_read_input_tokens | 198793 / 198793 | 232314 / 232314 | -33521 | -33521 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 1/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 1/1 | 1/1 |
