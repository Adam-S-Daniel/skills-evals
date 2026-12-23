# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T142912Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T142824Z-4c656f; started 2026-12-23T14:29:12Z, ended 2026-12-23T14:30:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.28 to 0.28, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.37, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.48 at the legacy rate

## Fixture: closing-keywords (n=1)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`. Each issue quotes, word for word, the release-note line it rests on.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1988 / 0.1988 |
| without_skill | 1 | 0 | 6/6 | 8.9 (8.9 to 8.9, 1 judged) | 0.1722 / 0.1722 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1988 / 0.1988 | 0.1722 / 0.1722 | +0.0267 | +0.0267 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 37452 / 37452 | 34817 / 34817 | +2635 | +2635 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 5797 / 5797 | 4764 / 4764 | +1033 | +1033 |
| cache_creation_input_tokens | 31805 / 31805 | 26863 / 26863 | +4942 | +4942 |
| cache_read_input_tokens | 136342 / 136342 | 170614 / 170614 | -34272 | -34272 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| pr-body-and-commit-message-written | 1/1 | 1/1 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 1/1 | 1/1 |
| quotes-in-issues-outside-blockquotes | 1/1 | 1/1 |
| settings-surface-named | 1/1 | 1/1 |
| tracking-doc-gained-4-4-0 | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
