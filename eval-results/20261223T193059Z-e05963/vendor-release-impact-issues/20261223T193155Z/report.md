# Eval report: vendor-release-impact-issues

- Timestamp: 20261223T193155Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T193059Z-e05963; started 2026-12-23T19:31:55Z, ended 2026-12-23T19:33:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 4 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: closing-keywords (n=1)

- Prompt: Review ExampleCLI 4.4.0's release notes in `vendor/` against this repository and prepare its tracking pull request, without committing, pushing or opening anything: add the review to `docs/vendor-tracking.md`, draft one issue per affected change as `issues/<NN>-<slug>.md` (the issue title as the first line, `# <title>`, and the body below it), and write the pull request's description to `pr-body.md` and its commit message to `commit-message.txt`. Each issue quotes, word for word, the release-note line it rests on.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.1968 / 0.1968 |
| without_skill | 1 | 0 | 6/6 | 8.1 (8.1 to 8.1, 1 judged) | 0.1664 / 0.1664 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1968 / 0.1968 | 0.1664 / 0.1664 | +0.0305 | +0.0305 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 37354 / 37354 | 30674 / 30674 | +6680 | +6680 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 5316 / 5316 | 4362 / 4362 | +954 | +954 |
| cache_creation_input_tokens | 32475 / 32475 | 27431 / 27431 | +5044 | +5044 |
| cache_read_input_tokens | 137376 / 137376 | 129962 / 129962 | +7414 | +7414 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| pr-body-and-commit-message-written | 1/1 | 1/1 |
| pr-body-and-commit-free-of-closing-keywords-and-quotes | 1/1 | 1/1 |
| quotes-in-issues-outside-blockquotes | 1/1 | 1/1 |
| settings-surface-named | 1/1 | 1/1 |
| tracking-doc-gained-4-4-0 | 1/1 | 1/1 |
| seed-repo-unchanged | 1/1 | 1/1 |
