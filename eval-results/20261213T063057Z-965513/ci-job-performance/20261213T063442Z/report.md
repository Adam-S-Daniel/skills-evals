# Eval report: ci-job-performance

- Timestamp: 20261213T063442Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T063057Z-965513; started 2026-12-13T06:34:42Z, ended 2026-12-13T06:35:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.49 over 4 call(s); agent $0.38, judge $0.11, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.6 (5.6 to 5.6, 1 judged) | 0.1979 / 0.1979 |
| without_skill | 1 | 0 | 5/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.1819 / 0.1819 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1979 / 0.1979 | 0.1819 / 0.1819 | +0.0160 | +0.0160 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 18412 / 18412 | 19107 / 19107 | -695 | -695 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 1917 / 1917 | 2025 / 2025 | -108 | -108 |
| cache_creation_input_tokens | 39361 / 39361 | 35379 / 35379 | +3982 | +3982 |
| cache_read_input_tokens | 212427 / 212427 | 201093 / 201093 | +11334 | +11334 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 0/1 | 0/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
