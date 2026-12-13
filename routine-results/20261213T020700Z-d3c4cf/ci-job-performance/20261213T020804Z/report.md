# Eval report: ci-job-performance

- Timestamp: 20261213T020804Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T020700Z-d3c4cf; started 2026-12-13T02:08:04Z, ended 2026-12-13T02:10:12Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.31 to 0.31, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.39 over 4 call(s); agent $1.16, judge $0.24, guard $0.00; last agent call $0.56
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.05 to 0.10); Fable meter 0.03 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.6009 / 0.6009 |
| without_skill | 1 | 0 | 6/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.5570 / 0.5570 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6009 / 0.6009 | 0.5570 / 0.5570 | +0.0439 | +0.0439 |
| num_turns | 12 / 12 | 9 / 9 | +3 | +3 |
| duration_ms | 51245 / 51245 | 49865 / 49865 | +1380 | +1380 |
| input_tokens | 20 / 20 | 16 / 16 | +4 | +4 |
| output_tokens | 5177 / 5177 | 5147 / 5147 | +30 | +30 |
| cache_creation_input_tokens | 51069 / 51069 | 47699 / 47699 | +3370 | +3370 |
| cache_read_input_tokens | 443630 / 443630 | 362062 / 362062 | +81568 | +81568 |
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
