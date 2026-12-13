# Eval report: ci-job-performance

- Timestamp: 20261213T091928Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T091814Z-e97f82; started 2026-12-13T09:19:28Z, ended 2026-12-13T09:22:20Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.67 over 4 call(s); agent $1.39, judge $0.28, guard $0.00; last agent call $0.82
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.12); Fable meter 0.03 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 6.0 (6.0 to 6.0, 1 judged) | 0.5756 / 0.5756 |
| without_skill | 1 | 0 | 6/7 | 5.6 (5.6 to 5.6, 1 judged) | 0.8157 / 0.8157 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5756 / 0.5756 | 0.8157 / 0.8157 | -0.2401 | -0.2401 |
| num_turns | 10 / 10 | 14 / 14 | -4 | -4 |
| duration_ms | 59389 / 59389 | 82893 / 82893 | -23504 | -23504 |
| input_tokens | 22 / 22 | 26 / 26 | -4 | -4 |
| output_tokens | 5298 / 5298 | 7230 / 7230 | -1932 | -1932 |
| cache_creation_input_tokens | 46865 / 46865 | 65981 / 65981 | -19116 | -19116 |
| cache_read_input_tokens | 433746 / 433746 | 672434 / 672434 | -238688 | -238688 |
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
