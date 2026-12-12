# Eval report: ci-job-performance

- Timestamp: 20261212T222436Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T222314Z-56b624; started 2026-12-12T22:24:36Z, ended 2026-12-12T22:26:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.41, judge $0.57, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.08); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 3.8 (3.8 to 3.8, 1 judged) | 0.2278 / 0.2278 |
| without_skill | 1 | 0 | 5/7 | 5.6 (5.6 to 5.6, 1 judged) | 0.1803 / 0.1803 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2278 / 0.2278 | 0.1803 / 0.1803 | +0.0475 | +0.0475 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 35124 / 35124 | 19900 / 19900 | +15224 | +15224 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 2406 / 2406 | 2083 / 2083 | +323 | +323 |
| cache_creation_input_tokens | 42910 / 42910 | 34888 / 34888 | +8022 | +8022 |
| cache_read_input_tokens | 320822 / 320822 | 199091 / 199091 | +121731 | +121731 |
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
