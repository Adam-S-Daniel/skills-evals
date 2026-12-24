# Eval report: ci-job-performance

- Timestamp: 20261224T023518Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023419Z-fc76fb; started 2026-12-24T02:35:18Z, ended 2026-12-24T02:37:42Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.42 over 4 call(s); agent $1.12, judge $0.30, guard $0.00; last agent call $0.47
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.11 to 0.12); Fable meter 0.04 points; 2 role total(s) without token counts priced from $1.11 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.6513 / 0.6513 |
| without_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.4682 / 0.4682 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6513 / 0.6513 | 0.4682 / 0.4682 | +0.1831 | +0.1831 |
| num_turns | 10 / 10 | 11 / 11 | -1 | -1 |
| duration_ms | 54337 / 54337 | 55712 / 55712 | -1375 | -1375 |
| input_tokens | 18 / 18 | 16 / 16 | +2 | +2 |
| output_tokens | 4441 / 4441 | 4768 / 4768 | -327 | -327 |
| cache_creation_input_tokens | 60797 / 60797 | 38841 / 38841 | +21956 | +21956 |
| cache_read_input_tokens | 347130 / 347130 | 275834 / 275834 | +71296 | +71296 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
