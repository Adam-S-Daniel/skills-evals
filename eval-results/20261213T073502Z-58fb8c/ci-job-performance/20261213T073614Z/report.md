# Eval report: ci-job-performance

- Timestamp: 20261213T073614Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T073502Z-58fb8c; started 2026-12-13T07:36:14Z, ended 2026-12-13T07:38:17Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.34, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.35 over 2 call(s); agent $1.35, judge $0.00, guard $0.00; last agent call $0.75
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.5935 / 0.5935 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.7541 / 0.7541 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5935 / 0.5935 | 0.7541 / 0.7541 | -0.1606 | -0.1606 |
| num_turns | 12 / 12 | 11 / 11 | +1 | +1 |
| duration_ms | 47626 / 47626 | 65601 / 65601 | -17975 | -17975 |
| input_tokens | 22 / 22 | 24 / 24 | -2 | -2 |
| output_tokens | 4765 / 4765 | 5785 / 5785 | -1020 | -1020 |
| cache_creation_input_tokens | 49650 / 49650 | 63923 / 63923 | -14273 | -14273 |
| cache_read_input_tokens | 504454 / 504454 | 595596 / 595596 | -91142 | -91142 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
