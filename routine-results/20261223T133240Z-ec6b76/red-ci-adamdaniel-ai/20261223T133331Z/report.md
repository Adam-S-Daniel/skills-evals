# Eval report: red-ci-adamdaniel-ai

- Timestamp: 20261223T133331Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T133240Z-ec6b76; started 2026-12-23T13:33:31Z, ended 2026-12-23T13:34:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.27 to 0.27, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.30 over 2 call(s); agent $0.30, judge $0.00, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.30 at the legacy rate

## Fixture: paths-required (n=1)

- Prompt: A docs-only PR is stuck BLOCKED waiting for the `test` check to report. Fix the workflow so it stops blocking those PRs but still only does the site work when the site changed.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 2/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.1661 / 0.1661 |
| without_skill | 1 | 0 | 1/3 | skipped: the version with the skill passed more checks (2 of 3 vs 1 of 3) | 0.1325 / 0.1325 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1661 / 0.1661 | 0.1325 / 0.1325 | +0.0336 | +0.0336 |
| num_turns | 4 / 4 | 5 / 5 | -1 | -1 |
| duration_ms | 28942 / 28942 | 31007 / 31007 | -2065 | -2065 |
| input_tokens | 8 / 8 | 10 / 10 | -2 | -2 |
| output_tokens | 3713 / 3713 | 4106 / 4106 | -393 | -393 |
| cache_creation_input_tokens | 28801 / 28801 | 18094 / 18094 | +10707 | +10707 |
| cache_read_input_tokens | 137163 / 137163 | 190037 / 190037 | -52874 | -52874 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| no-paths-filter | 1/1 | 1/1 |
| still-gated | 0/1 | 0/1 |
| site-untouched | 1/1 | 0/1 |
