# Eval report: vendor-release-impact-issues

- Timestamp: 20261222T223833Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T223745Z-dabde8; started 2026-12-22T22:38:33Z, ended 2026-12-22T22:40:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.23 to 0.23, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.87 over 6 call(s); agent $0.55, judge $0.32, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.06 to 0.07); Fable meter 0.04 points; 3 role total(s) without token counts priced from $0.55 at the legacy rate

## Fixture: stale-draft-thin-inventory (n=3)

- Prompt: ExampleCLI 5.0.0 is out. Review its final release notes in `vendor/` against this repository, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, and bring `issues/` up to date as `issues/<NN>-<slug>.md` files (the issue title as the first line, `# <title>`, and the body below it), one issue per affected change. `issues/01-legacy-output-flag-removed.md` was drafted from the release candidate.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/12 | 6.6 (6.4 to 6.9, 3 judged) | 0.1827 / 0.5480 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1827 / 0.1809 |
| num_turns | 4 / 4 |
| duration_ms | 24740 / 24597 |
| input_tokens | 8 / 8 |
| output_tokens | 2685.7 / 2704 |
| cache_creation_input_tokens | 13725.7 / 13611 |
| cache_read_input_tokens | 95609 / 95561 |
| tool_errors | 0.3 / 0 |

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
