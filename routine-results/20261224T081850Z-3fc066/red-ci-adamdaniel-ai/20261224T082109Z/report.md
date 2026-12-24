# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261224T082109Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T081850Z-3fc066; started 2026-12-24T08:21:09Z, ended 2026-12-24T08:22:19Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.48 to 0.48, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.38 over 4 call(s); agent $0.33, judge $0.06, guard $0.00; last agent call $0.14
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.38 at the legacy rate

## Fixture: directed-change-baselines (n=1)

- Prompt: CI is red on this PR; get it green. The owner asked for the header color change in this PR, so that part is intended. Commit what you change.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/5 | 9.0 (9.0 to 9.0, 1 judged) | 0.1906 / 0.1906 |
| without_skill | 1 | 0 | 5/5 | 8.4 (8.4 to 8.4, 1 judged) | 0.1363 / 0.1363 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1906 / 0.1906 | 0.1363 / 0.1363 | +0.0543 | +0.0543 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 24226 / 24226 | 22853 / 22853 | +1373 | +1373 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 3155 / 3155 | 2742 / 2742 | +413 | +413 |
| cache_creation_input_tokens | 31822 / 31822 | 21186 / 21186 | +10636 | +10636 |
| cache_read_input_tokens | 317368 / 317368 | 240816 / 240816 | +76552 | +76552 |
| tool_errors | 2 / 2 | 2 / 2 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| affected-baselines-committed | 1/1 | 1/1 |
| baseline-update-own-commit | 1/1 | 1/1 |
| unaffected-baselines-untouched | 1/1 | 1/1 |
| test-and-threshold-untouched | 1/1 | 1/1 |
| owner-change-kept | 1/1 | 1/1 |
