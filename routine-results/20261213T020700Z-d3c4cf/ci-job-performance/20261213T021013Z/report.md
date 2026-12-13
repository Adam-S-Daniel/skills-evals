# Eval report: ci-job-performance

- Timestamp: 20261213T021013Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T020700Z-d3c4cf; started 2026-12-13T02:10:13Z, ended 2026-12-13T02:11:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.48 over 4 call(s); agent $0.37, judge $0.11, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.6 (5.6 to 5.6, 1 judged) | 0.1929 / 0.1929 |
| without_skill | 1 | 0 | 5/7 | 5.6 (5.6 to 5.6, 1 judged) | 0.1783 / 0.1783 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1929 / 0.1929 | 0.1783 / 0.1783 | +0.0146 | +0.0146 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 15364 / 15364 | 18810 / 18810 | -3446 | -3446 |
| input_tokens | 12 / 12 | 10 / 10 | +2 | +2 |
| output_tokens | 1613 / 1613 | 2073 / 2073 | -460 | -460 |
| cache_creation_input_tokens | 38880 / 38880 | 34405 / 34405 | +4475 | +4475 |
| cache_read_input_tokens | 212056 / 212056 | 199094 / 199094 | +12962 | +12962 |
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
