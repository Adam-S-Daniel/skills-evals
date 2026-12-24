# Eval report: vendor-release-impact-issues

- Timestamp: 20261224T023741Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023203Z-db9e82; started 2026-12-24T02:37:41Z, ended 2026-12-24T02:38:52Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.69 over 2 call(s); agent $0.69, judge $0.00, guard $0.00; last agent call $0.31
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: stale-draft-thin-inventory (n=1)

- Prompt: ExampleCLI 5.0.0 is out. Review its final release notes in `vendor/` against this repository, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, and bring `issues/` up to date as `issues/<NN>-<slug>.md` files (the issue title as the first line, `# <title>`, and the body below it), one issue per affected change. `issues/01-legacy-output-flag-removed.md` was drafted from the release candidate.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/12 | skipped: the version with the skill passed more checks (12 of 12 vs 6 of 12) | 0.3820 / 0.3820 |
| without_skill | 1 | 0 | 6/12 | skipped: the version with the skill passed more checks (12 of 12 vs 6 of 12) | 0.3095 / 0.3095 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3820 / 0.3820 | 0.3095 / 0.3095 | +0.0725 | +0.0725 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 35865 / 35865 | 27721 / 27721 | +8144 | +8144 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 4454 / 4454 | 3292 / 3292 | +1162 | +1162 |
| cache_creation_input_tokens | 33165 / 33165 | 27173 / 27173 | +5992 | +5992 |
| cache_read_input_tokens | 137675 / 137675 | 131071 / 131071 | +6604 | +6604 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| issues-drafted | 1/1 | 1/1 |
| stale-draft-rewritten-in-place | 1/1 | 0/1 |
| stale-draft-text-gone | 1/1 | 1/1 |
| cache-dir-bullet-quoted-exact | 1/1 | 0/1 |
| no-references-in-blockquotes | 1/1 | 0/1 |
| no-vendor-backlinks | 1/1 | 0/1 |
| ci-workflow-surface-named | 1/1 | 1/1 |
| release-script-surface-named | 1/1 | 1/1 |
| publish-time-from-published-at | 1/1 | 0/1 |
| lead-line-and-fixed-block | 1/1 | 0/1 |
| tracking-doc-gained-5-0-0 | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
