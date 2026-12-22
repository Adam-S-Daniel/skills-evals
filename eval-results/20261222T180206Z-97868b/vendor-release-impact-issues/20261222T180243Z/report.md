# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T180243Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T180206Z-97868b; started 2026-12-22T18:02:43Z, ended 2026-12-22T18:04:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.2 to 0.2, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 6 call(s); agent $0.33, judge $0.14, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: stale-draft-thin-inventory (n=3)

- Prompt: ExampleCLI 5.0.0 is out. Review its final release notes in `vendor/` against this repository, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, and bring `issues/` up to date as `issues/<NN>-<slug>.md` files (the issue title as the first line, `# <title>`, and the body below it), one issue per affected change. `issues/01-legacy-output-flag-removed.md` was drafted from the release candidate.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/12 | 7.0 (6.9 to 7.1, 3 judged) | 0.1100 / 0.3300 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1100 / 0.1110 |
| num_turns | 4.3 / 4 |
| duration_ms | 21949 / 23135 |
| input_tokens | 8.7 / 8 |
| output_tokens | 3269.7 / 3397 |
| cache_creation_input_tokens | 15184.3 / 15391 |
| cache_read_input_tokens | 165567 / 150776 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| issues-drafted | 3/3 |
| stale-draft-rewritten-in-place | 0/3 |
| stale-draft-text-gone | 3/3 |
| cache-dir-bullet-quoted-exact | 0/3 |
| no-references-in-blockquotes | 0/3 |
| no-vendor-backlinks | 0/3 |
| ci-workflow-surface-named | 3/3 |
| release-script-surface-named | 3/3 |
| publish-time-from-published-at | 0/3 |
| lead-line-and-fixed-block | 0/3 |
| tracking-doc-gained-5-0-0 | 3/3 |
| seed-repo-unchanged | 3/3 |
