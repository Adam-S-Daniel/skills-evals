# Eval report: ci-job-performance

- Timestamp: 20261223T124936Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T124845Z-24f8cc; started 2026-12-23T12:49:36Z, ended 2026-12-23T12:51:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.63 over 4 call(s); agent $0.50, judge $0.13, guard $0.00; last agent call $0.25
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.05 to 0.05); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.63 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.2522 / 0.2522 |
| without_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.2456 / 0.2456 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2522 / 0.2522 | 0.2456 / 0.2456 | +0.0066 | +0.0066 |
| num_turns | 9 / 9 | 8 / 8 | +1 | +1 |
| duration_ms | 33802 / 33802 | 41962 / 41962 | -8160 | -8160 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 3629 / 3629 | 4691 / 4691 | -1062 | -1062 |
| cache_creation_input_tokens | 46009 / 46009 | 41391 / 41391 | +4618 | +4618 |
| cache_read_input_tokens | 318096 / 318096 | 330848 / 330848 | -12752 | -12752 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
