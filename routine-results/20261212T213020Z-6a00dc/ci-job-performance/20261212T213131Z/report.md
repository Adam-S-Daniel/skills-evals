# Eval report: ci-job-performance

- Timestamp: 20261212T213131Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T213020Z-6a00dc; started 2026-12-12T21:31:31Z, ended 2026-12-12T21:32:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.29 to 0.29, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.52 over 4 call(s); agent $0.40, judge $0.12, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.05); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.2 (5.2 to 5.2, 1 judged) | 0.2214 / 0.2214 |
| without_skill | 1 | 0 | 5/7 | 4.6 (4.6 to 4.6, 1 judged) | 0.1784 / 0.1784 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2214 / 0.2214 | 0.1784 / 0.1784 | +0.0430 | +0.0430 |
| num_turns | 9 / 9 | 5 / 5 | +4 | +4 |
| duration_ms | 29355 / 29355 | 19254 / 19254 | +10101 | +10101 |
| input_tokens | 16 / 16 | 10 / 10 | +6 | +6 |
| output_tokens | 2529 / 2529 | 1845 / 1845 | +684 | +684 |
| cache_creation_input_tokens | 41154 / 41154 | 34981 / 34981 | +6173 | +6173 |
| cache_read_input_tokens | 314233 / 314233 | 199974 / 199974 | +114259 | +114259 |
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
