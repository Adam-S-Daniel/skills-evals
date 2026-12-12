# Eval report: ci-job-performance

- Timestamp: 20261212T100451Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261212T100343Z-9f5267; started 2026-12-12T10:04:51Z, ended 2026-12-12T10:05:46Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.18, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.31 over 2 call(s); agent $0.31, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.03); Fable meter 0.00 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.1838 / 0.1838 |
| without_skill | 1 | 0 | 5/7 | skipped: the version with the skill passed more checks (6 of 7 vs 5 of 7) | 0.1278 / 0.1278 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1838 / 0.1838 | 0.1278 / 0.1278 | +0.0560 | +0.0560 |
| num_turns | 8 / 8 | 5 / 5 | +3 | +3 |
| duration_ms | 23420 / 23420 | 21722 / 21722 | +1698 | +1698 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 2381 / 2381 | 2334 / 2334 | +47 | +47 |
| cache_creation_input_tokens | 34180 / 34180 | 21355 / 21355 | +12825 | +12825 |
| cache_read_input_tokens | 232126 / 232126 | 189979 / 189979 | +42147 | +42147 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 0/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
