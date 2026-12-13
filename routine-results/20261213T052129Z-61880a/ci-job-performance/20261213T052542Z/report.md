# Eval report: ci-job-performance

- Timestamp: 20261213T052542Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T052129Z-61880a; started 2026-12-13T05:25:42Z, ended 2026-12-13T05:26:50Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 2 call(s); agent $0.43, judge $0.00, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.2529 / 0.2529 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.1772 / 0.1772 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2529 / 0.2529 | 0.1772 / 0.1772 | +0.0757 | +0.0757 |
| num_turns | 10 / 10 | 5 / 5 | +5 | +5 |
| duration_ms | 42085 / 42085 | 18042 / 18042 | +24043 | +24043 |
| input_tokens | 18 / 18 | 10 / 10 | +8 | +8 |
| output_tokens | 3050 / 3050 | 1857 / 1857 | +1193 | +1193 |
| cache_creation_input_tokens | 46042 / 46042 | 34664 / 34664 | +11378 | +11378 |
| cache_read_input_tokens | 382158 / 382158 | 199452 / 199452 | +182706 | +182706 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 0/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
