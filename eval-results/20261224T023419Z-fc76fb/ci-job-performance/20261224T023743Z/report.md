# Eval report: ci-job-performance

- Timestamp: 20261224T023743Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023419Z-fc76fb; started 2026-12-24T02:37:43Z, ended 2026-12-24T02:39:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.72 over 4 call(s); agent $0.59, judge $0.13, guard $0.00; last agent call $0.28
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.71 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.3057 / 0.3057 |
| without_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.2840 / 0.2840 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3057 / 0.3057 | 0.2840 / 0.2840 | +0.0217 | +0.0217 |
| num_turns | 10 / 10 | 8 / 8 | +2 | +2 |
| duration_ms | 55893 / 55893 | 37784 / 37784 | +18109 | +18109 |
| input_tokens | 20 / 20 | 16 / 16 | +4 | +4 |
| output_tokens | 5722 / 5722 | 4797 / 4797 | +925 | +925 |
| cache_creation_input_tokens | 50871 / 50871 | 49112 / 49112 | +1759 | +1759 |
| cache_read_input_tokens | 381333 / 381333 | 395441 / 395441 | -14108 | -14108 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
