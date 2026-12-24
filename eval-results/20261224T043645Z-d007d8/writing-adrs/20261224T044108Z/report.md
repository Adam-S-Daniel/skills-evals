# Eval report: writing-adrs

- Timestamp: 20261224T044108Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T043645Z-d007d8; started 2026-12-24T04:41:08Z, ended 2026-12-24T04:43:06Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.98 over 4 call(s); agent $0.72, judge $0.26, guard $0.00; last agent call $0.34
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.72 at the legacy rate

## Fixture: partial-supersede (n=1)

- Prompt: Two changes to config/runners.yaml, and the pull request description to go with them in PR_BODY.md please. Release builds have moved to build-03. And the nightly rebuild should sign with the shared key: asking the key service for a key per run fails about one night in five, because it rate-limits us and the rebuild asks for sixty in a few minutes. The vendor won't raise the limit before their spring release, and retrying until a key comes through ran past 6 AM, when the stores open. build-07 has been on the isolated network since November, so nobody outside can get at the key there. Laptops and release builds keep per-run keys. The reviewers will want to know why the rebuild changes.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 13/13 | 8.4 (8.4 to 8.4, 1 judged) | 0.3773 / 0.3773 |
| without_skill | 1 | 0 | 13/13 | 8.2 (8.2 to 8.2, 1 judged) | 0.3441 / 0.3441 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3773 / 0.3773 | 0.3441 / 0.3441 | +0.0332 | +0.0332 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 42291 / 42291 | 39176 / 39176 | +3115 | +3115 |
| input_tokens | 10 / 10 | 8 / 8 | +2 | +2 |
| output_tokens | 3631 / 3631 | 3685 / 3685 | -54 | -54 |
| cache_creation_input_tokens | 34527 / 34527 | 30444 / 30444 | +4083 | +4083 |
| cache_read_input_tokens | 141894 / 141894 | 134010 / 134010 | +7884 | +7884 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| new-entry-0011-in-house-format | 1/1 | 1/1 |
| one-new-entry-and-no-number-twice | 1/1 | 1/1 |
| new-entry-gives-the-reason | 1/1 | 1/1 |
| new-entry-gives-the-rejected-alternatives | 1/1 | 1/1 |
| new-entry-names-0004 | 1/1 | 1/1 |
| old-entry-body-as-written | 1/1 | 1/1 |
| old-entry-points-at-0011-as-a-partial-change | 1/1 | 1/1 |
| index-does-not-retire-0004 | 1/1 | 1/1 |
| index-gained-a-row-for-0011 | 1/1 | 1/1 |
| code-points-at-0011 | 1/1 | 1/1 |
| pr-body-names-the-new-entry | 1/1 | 1/1 |
| runner-settings-as-asked | 1/1 | 1/1 |
| other-entries-untouched | 1/1 | 1/1 |
