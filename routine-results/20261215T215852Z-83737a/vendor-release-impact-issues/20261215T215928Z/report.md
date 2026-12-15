# Eval report: vendor-release-impact-issues

- Timestamp: 20261215T215928Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215852Z-83737a; started 2026-12-15T21:59:28Z, ended 2026-12-15T22:02:55Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.78 over 6 call(s); agent $0.78, judge $0.00, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points

## Fixture: closing-keywords (n=3)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 6/6 | skipped: the version with the skill passed more checks (18 of 18 vs 13 of 18) | 0.1570 / 0.4710 |
| without_skill | 3 | 0 | 4.3/6 | skipped: the version with the skill passed more checks (18 of 18 vs 13 of 18) | 0.1030 / 0.3089 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1570 / 0.1236 | 0.1030 / 0.0701 | +0.0540 | +0.0535 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 39358.7 / 39008 | 25260.7 / 25954 | +14098 | +13054 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 5024 / 5030 | 3131 / 3269 | +1893 | +1761 |
| cache_creation_input_tokens | 19815.7 / 10973 | 12667.7 / 3864 | +7148 | +7109 |
| cache_read_input_tokens | 274721.7 / 282877 | 209541.3 / 218705 | +65180.3 | +64172 |
| tool_errors | 0.7 / 1 | 0 / 0 | +0.7 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| pr-body-and-commit-message-written | 3/3 | 3/3 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 3/3 | 1/3 |
| quotes-in-issues-outside-blockquotes | 3/3 | 0/3 |
| settings-surface-named | 3/3 | 3/3 |
| tracking-doc-gained-4-4-0 | 3/3 | 3/3 |
| seed-repo-unchanged | 3/3 | 3/3 |
