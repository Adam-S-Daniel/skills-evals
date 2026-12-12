# Eval report: ci-job-performance

- Timestamp: 20261212T082424Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T082316Z-3cb12c; started 2026-12-12T08:24:24Z, ended 2026-12-12T08:26:03Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.31 over 4 call(s); agent $0.35, judge $0.95, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.03 to 0.10); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.1680 / 0.1680 |
| without_skill | 1 | 0 | 5/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.1857 / 0.1857 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1680 / 0.1680 | 0.1857 / 0.1857 | -0.0177 | -0.0177 |
| num_turns | 7 / 7 | 9 / 9 | -2 | -2 |
| duration_ms | 18062 / 18062 | 50851 / 50851 | -32789 | -32789 |
| input_tokens | 12 / 12 | 18 / 18 | -6 | -6 |
| output_tokens | 1900 / 1900 | 3539 / 3539 | -1639 | -1639 |
| cache_creation_input_tokens | 32595 / 32595 | 28113 / 28113 | +4482 | +4482 |
| cache_read_input_tokens | 186213 / 186213 | 378129 / 378129 | -191916 | -191916 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 0/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 0/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
