# Eval report: ci-job-performance

- Timestamp: 20261223T214937Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T214842Z-2b6989; started 2026-12-23T21:49:37Z, ended 2026-12-23T21:51:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.71 over 4 call(s); agent $0.59, judge $0.12, guard $0.00; last agent call $0.27
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.06); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.70 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.3156 / 0.3156 |
| without_skill | 1 | 0 | 6/7 | 6.2 (6.2 to 6.2, 1 judged) | 0.2730 / 0.2730 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3156 / 0.3156 | 0.2730 / 0.2730 | +0.0426 | +0.0426 |
| num_turns | 11 / 11 | 7 / 7 | +4 | +4 |
| duration_ms | 57624 / 57624 | 38766 / 38766 | +18858 | +18858 |
| input_tokens | 20 / 20 | 14 / 14 | +6 | +6 |
| output_tokens | 5787 / 5787 | 5142 / 5142 | +645 | +645 |
| cache_creation_input_tokens | 52551 / 52551 | 46670 / 46670 | +5881 | +5881 |
| cache_read_input_tokens | 388282 / 388282 | 348733 / 348733 | +39549 | +39549 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
