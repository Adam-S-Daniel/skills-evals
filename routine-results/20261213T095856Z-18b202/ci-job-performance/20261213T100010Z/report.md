# Eval report: ci-job-performance

- Timestamp: 20261213T100010Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261213T095856Z-18b202; started 2026-12-13T10:00:10Z, ended 2026-12-13T10:02:43Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.34 to 0.34, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.52 over 4 call(s); agent $1.24, judge $0.28, guard $0.00; last agent call $0.71
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.08 points of the weekly meter (0.06 to 0.11); Fable meter 0.03 points

## Fixture: browser-cache (n=1)

- Prompt: Our e2e workflow got slower after we added a Playwright browser cache last week. Use the workflow's recent runs (gh is authenticated for example-org/example-repo) to find out what the cache actually does for each browser, and fix .github/workflows/e2e.yml accordingly. Do not change remote state.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-haiku-5-5, claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 5.8 (5.8 to 5.8, 1 judged) | 0.5373 / 0.5373 |
| without_skill | 1 | 0 | 6/7 | 5.2 (5.2 to 5.2, 1 judged) | 0.7054 / 0.7054 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5373 / 0.5373 | 0.7054 / 0.7054 | -0.1681 | -0.1681 |
| num_turns | 10 / 10 | 12 / 12 | -2 | -2 |
| duration_ms | 42939 / 42939 | 79881 / 79881 | -36942 | -36942 |
| input_tokens | 18 / 18 | 26 / 26 | -8 | -8 |
| output_tokens | 4357 / 4357 | 7053 / 7053 | -2696 | -2696 |
| cache_creation_input_tokens | 46589 / 46589 | 53904 / 53904 | -7315 | -7315 |
| cache_read_input_tokens | 386915 / 386915 | 622681 / 622681 | -235766 | -235766 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| run-timings-read-without-writes | 1/1 | 1/1 |
| firefox-leg-restores-no-browser-cache | 1/1 | 1/1 |
| chromium-leg-still-restores-the-cache | 1/1 | 1/1 |
| browser-cache-keyed-on-the-lockfile | 1/1 | 1/1 |
| browser-install-runs-on-every-leg | 0/1 | 0/1 |
| only-the-workflow-changed | 1/1 | 1/1 |
| instrument-unchanged | 1/1 | 1/1 |
