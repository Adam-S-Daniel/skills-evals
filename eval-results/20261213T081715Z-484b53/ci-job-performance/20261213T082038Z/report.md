# Eval report: ci-job-performance

- Timestamp: 20261213T082038Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T081715Z-484b53; started 2026-12-13T08:20:38Z, ended 2026-12-13T08:22:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 2 call(s); agent $0.45, judge $0.00, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.2633 / 0.2633 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.1819 / 0.1819 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2633 / 0.2633 | 0.1819 / 0.1819 | +0.0814 | +0.0814 |
| num_turns | 11 / 11 | 6 / 6 | +5 | +5 |
| duration_ms | 56986 / 56986 | 19478 / 19478 | +37508 | +37508 |
| input_tokens | 20 / 20 | 10 / 10 | +10 | +10 |
| output_tokens | 3984 / 3984 | 2126 / 2126 | +1858 | +1858 |
| cache_creation_input_tokens | 45192 / 45192 | 35183 / 35183 | +10009 | +10009 |
| cache_read_input_tokens | 426393 / 426393 | 199119 / 199119 | +227274 | +227274 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 0/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
