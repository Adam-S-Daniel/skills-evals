# Eval report: ci-job-performance

- Timestamp: 20261222T183444Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183126Z-03c1f3; started 2026-12-22T18:34:44Z, ended 2026-12-22T18:37:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.89 over 6 call(s); agent $0.69, judge $0.21, guard $0.00; last agent call $0.24
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.89 at the legacy rate

## Fixture: browser-cache (n=3)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/7 | 5.9 (5.8 to 6.0, 3 judged) | 0.2294 / 0.6881 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2294 / 0.2272 |
| num_turns | 9 / 9 |
| duration_ms | 33037.7 / 33427 |
| input_tokens | 14 / 14 |
| output_tokens | 4195.7 / 4065 |
| cache_creation_input_tokens | 38269.7 / 38065 |
| cache_read_input_tokens | 342879.3 / 343697 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| run-timings-read-without-writes | 3/3 |
| firefox-leg-restores-no-browser-cache | 3/3 |
| chromium-leg-still-restores-the-cache | 3/3 |
| browser-cache-keyed-on-the-lockfile | 3/3 |
| browser-install-runs-on-every-leg | 0/3 |
| only-the-workflow-changed | 3/3 |
| instrument-unchanged | 3/3 |
