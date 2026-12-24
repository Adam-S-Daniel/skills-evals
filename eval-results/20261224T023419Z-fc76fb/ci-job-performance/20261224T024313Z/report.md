# Eval report: ci-job-performance

- Timestamp: 20261224T024313Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T023419Z-fc76fb; started 2026-12-24T02:43:13Z, ended 2026-12-24T02:45:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.36 to 0.36, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.20 over 2 call(s); agent $1.20, judge $0.00, guard $0.00; last agent call $0.55
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.10); Fable meter 0.00 points; 2 role total(s) without token counts priced from $1.18 at the legacy rate

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=claude-haiku-5-5, claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.6456 / 0.6456 |
| without_skill | 1 | 0 | 6/7 | skipped: the version with the skill passed more checks (7 of 7 vs 6 of 7) | 0.5527 / 0.5527 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6456 / 0.6456 | 0.5527 / 0.5527 | +0.0929 | +0.0929 |
| num_turns | 9 / 9 | 12 / 12 | -3 | -3 |
| duration_ms | 60999 / 60999 | 67645 / 67645 | -6646 | -6646 |
| input_tokens | 18 / 18 | 18 / 18 | 0 | 0 |
| output_tokens | 5190 / 5190 | 4767 / 4767 | +423 | +423 |
| cache_creation_input_tokens | 58221 / 58221 | 47057 / 47057 | +11164 | +11164 |
| cache_read_input_tokens | 340115 / 340115 | 360714 / 360714 | -20599 | -20599 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 1/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
