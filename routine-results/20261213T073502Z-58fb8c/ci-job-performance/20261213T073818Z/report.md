# Eval report: ci-job-performance

- Timestamp: 20261213T073818Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T073502Z-58fb8c; started 2026-12-13T07:38:18Z, ended 2026-12-13T07:39:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.96 over 4 call(s); agent $0.39, judge $0.57, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.08); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.2083 / 0.2083 |
| without_skill | 1 | 0 | 5/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.1836 / 0.1836 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2083 / 0.2083 | 0.1836 / 0.1836 | +0.0248 | +0.0248 |
| num_turns | 6 / 6 | 5 / 5 | +1 | +1 |
| duration_ms | 35229 / 35229 | 19475 / 19475 | +15754 | +15754 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 2419 / 2419 | 2027 / 2027 | +392 | +392 |
| cache_creation_input_tokens | 39573 / 39573 | 35777 / 35777 | +3796 | +3796 |
| cache_read_input_tokens | 258135 / 258135 | 201605 / 201605 | +56530 | +56530 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 0/1 | 0/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
