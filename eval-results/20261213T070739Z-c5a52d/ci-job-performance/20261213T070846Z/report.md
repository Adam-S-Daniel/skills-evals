# Eval report: ci-job-performance

- Timestamp: 20261213T070846Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T070739Z-c5a52d; started 2026-12-13T07:08:46Z, ended 2026-12-13T07:11:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.79 over 4 call(s); agent $1.49, judge $0.30, guard $0.00; last agent call $0.90
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.06 to 0.13); Fable meter 0.04 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.5824 / 0.5824 |
| without_skill | 1 | 0 | 6/7 | 5.4 (5.4 to 5.4, 1 judged) | 0.9031 / 0.9031 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5824 / 0.5824 | 0.9031 / 0.9031 | -0.3207 | -0.3207 |
| num_turns | 10 / 10 | 13 / 13 | -3 | -3 |
| duration_ms | 55140 / 55140 | 76425 / 76425 | -21285 | -21285 |
| input_tokens | 22 / 22 | 26 / 26 | -4 | -4 |
| output_tokens | 4293 / 4293 | 7060 / 7060 | -2767 | -2767 |
| cache_creation_input_tokens | 49817 / 49817 | 74436 / 74436 | -24619 | -24619 |
| cache_read_input_tokens | 444465 / 444465 | 791830 / 791830 | -347365 | -347365 |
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
