# Eval report: ci-job-performance

- Timestamp: 20261213T031809Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T031707Z-d65fed; started 2026-12-13T03:18:09Z, ended 2026-12-13T03:21:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $2.56 over 4 call(s); agent $1.42, judge $1.15, guard $0.00; last agent call $0.74
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.13 points of the weekly meter (0.10 to 0.19); Fable meter 0.13 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.6794 / 0.6794 |
| without_skill | 1 | 0 | 6/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.7358 / 0.7358 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6794 / 0.6794 | 0.7358 / 0.7358 | -0.0564 | -0.0564 |
| num_turns | 12 / 12 | 12 / 12 | 0 | 0 |
| duration_ms | 79226 / 79226 | 84268 / 84268 | -5042 | -5042 |
| input_tokens | 24 / 24 | 24 / 24 | 0 | 0 |
| output_tokens | 5905 / 5905 | 7741 / 7741 | -1836 | -1836 |
| cache_creation_input_tokens | 55439 / 55439 | 56990 / 56990 | -1551 | -1551 |
| cache_read_input_tokens | 543199 / 543199 | 584710 / 584710 | -41511 | -41511 |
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
