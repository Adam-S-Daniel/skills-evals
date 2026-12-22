# Eval report: ci-job-performance

- Timestamp: 20261222T183209Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T183126Z-03c1f3; started 2026-12-22T18:32:09Z, ended 2026-12-22T18:34:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.21 to 0.21, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.57 over 6 call(s); agent $1.15, judge $0.42, guard $0.00; last agent call $0.38
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.12 points of the weekly meter (0.12 to 0.13); Fable meter 0.05 points; 3 role total(s) without token counts priced from $1.15 at the legacy rate

## Fixture: browser-cache (n=3)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 6/7 | 5.9 (5.6 to 6.0, 3 judged) | 0.3831 / 1.1492 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.3831 / 0.3777 |
| num_turns | 8 / 8 |
| duration_ms | 36041.7 / 34186 |
| input_tokens | 10.7 / 10 |
| output_tokens | 3657.7 / 3587 |
| cache_creation_input_tokens | 32810.7 / 33517 |
| cache_read_input_tokens | 236918.7 / 217046 |
| tool_errors | 1.3 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| run-timings-read-without-writes | 3/3 |
| firefox-leg-restores-no-browser-cache | 3/3 |
| chromium-leg-still-restores-the-cache | 3/3 |
| browser-cache-keyed-on-the-lockfile | 3/3 |
| browser-install-runs-on-every-leg | 0/3 |
| only-the-workflow-changed | 3/3 |
| instrument-unchanged | 3/3 |
