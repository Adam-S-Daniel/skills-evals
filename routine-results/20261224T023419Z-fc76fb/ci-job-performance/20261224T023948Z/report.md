# Eval report: ci-job-performance

- Timestamp: 20261224T023948Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023419Z-fc76fb; started 2026-12-24T02:39:48Z, ended 2026-12-24T02:41:38Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.17 over 2 call(s); agent $1.17, judge $0.00, guard $0.00; last agent call $0.57
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.09 to 0.10); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.16 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.5943 / 0.5943 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.5731 / 0.5731 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5943 / 0.5943 | 0.5731 / 0.5731 | +0.0212 | +0.0212 |
| num_turns | 10 / 10 | 10 / 10 | 0 | 0 |
| duration_ms | 54928 / 54928 | 44115 / 44115 | +10813 | +10813 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 4259 / 4259 | 4382 / 4382 | -123 | -123 |
| cache_creation_input_tokens | 55500 / 55500 | 53224 / 53224 | +2276 | +2276 |
| cache_read_input_tokens | 284095 / 284095 | 297963 / 297963 | -13868 | -13868 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
