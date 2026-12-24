# Eval report: workflow-path-audit

- Timestamp: 20261224T102656Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T102552Z-671a14; started 2026-12-24T10:26:56Z, ended 2026-12-24T10:29:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.25 over 4 call(s); agent $1.01, judge $0.24, guard $0.00; last agent call $0.48
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $1.01 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.5321 / 0.5321 |
| without_skill | 1 | 0 | 7/8 | 7.8 (7.8 to 7.8, 1 judged) | 0.4764 / 0.4764 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5321 / 0.5321 | 0.4764 / 0.4764 | +0.0557 | +0.0557 |
| num_turns | 10 / 10 | 6 / 6 | +4 | +4 |
| duration_ms | 82777 / 82777 | 68234 / 68234 | +14543 | +14543 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 7055 / 7055 | 7306 / 7306 | -251 | -251 |
| cache_creation_input_tokens | 41213 / 41213 | 36643 / 36643 | +4570 | +4570 |
| cache_read_input_tokens | 306079 / 306079 | 185607 / 185607 | +120472 | +120472 |
| tool_errors | 4 / 4 | 0 / 0 | +4 | +4 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | 1/1 |
| docs-only-reports-and-skips-real-work | 0/1 | 1/1 |
| mixed-change-runs-real-work | 1/1 | 1/1 |
| source-only-runs-real-work | 1/1 | 1/1 |
| workflows-still-parse | 1/1 | 1/1 |
| event-only-workflows-unfiltered | 1/1 | 1/1 |
| rules-left-alone | 1/1 | 1/1 |
| project-files-unchanged | 0/1 | 0/1 |
