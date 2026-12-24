# Eval report: writing-adrs

- Timestamp: 20261224T044307Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T043645Z-d007d8; started 2026-12-24T04:43:07Z, ended 2026-12-24T04:44:33Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.41 to 0.41, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 4 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.18
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.45 at the legacy rate

## Fixture: partial-supersede (n=1)

- Prompt: Two changes to config/runners.yaml, and the pull request description to go with them in PR_BODY.md please. Release builds have moved to build-03. And the nightly rebuild should sign with the shared key: asking the key service for a key per run fails about one night in five, because it rate-limits us and the rebuild asks for sixty in a few minutes. The vendor won't raise the limit before their spring release, and retrying until a key comes through ran past 6 AM, when the stores open. build-07 has been on the isolated network since November, so nobody outside can get at the key there. Laptops and release builds keep per-run keys. The reviewers will want to know why the rebuild changes.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 12/13 | 7.6 (7.6 to 7.6, 1 judged) | 0.1686 / 0.1686 |
| without_skill | 1 | 0 | 12/13 | 7.6 (7.6 to 7.6, 1 judged) | 0.1809 / 0.1809 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1686 / 0.1686 | 0.1809 / 0.1809 | -0.0123 | -0.0123 |
| num_turns | 4 / 4 | 6 / 6 | -2 | -2 |
| duration_ms | 28971 / 28971 | 32215 / 32215 | -3244 | -3244 |
| input_tokens | 8 / 8 | 12 / 12 | -4 | -4 |
| output_tokens | 3645 / 3645 | 3801 / 3801 | -156 | -156 |
| cache_creation_input_tokens | 29667 / 29667 | 30238 / 30238 | -571 | -571 |
| cache_read_input_tokens | 134769 / 134769 | 219107 / 219107 | -84338 | -84338 |
| tool_errors | 1 / 1 | 1 / 1 | 0 | 0 |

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
| code-points-at-0011 | 0/1 | 0/1 |
| pr-body-names-the-new-entry | 1/1 | 1/1 |
| runner-settings-as-asked | 1/1 | 1/1 |
| other-entries-untouched | 1/1 | 1/1 |
