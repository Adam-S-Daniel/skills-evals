# Eval report: writing-adrs

- Timestamp: 20261224T064914Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T064624Z-67266b; started 2026-12-24T06:49:14Z, ended 2026-12-24T06:50:26Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.45 to 0.45, from 2 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.36 over 2 call(s); agent $0.36, judge $0.00, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 2 role total(s) without token counts priced from $0.36 at the legacy rate

## Fixture: partial-supersede (n=1)

- Prompt: Two changes to config/runners.yaml, and the pull request description to go with them in PR_BODY.md please. Release builds have moved to build-03. And the nightly rebuild should sign with the shared key: asking the key service for a key per run fails about one night in five, because it rate-limits us and the rebuild asks for sixty in a few minutes. The vendor won't raise the limit before their spring release, and retrying until a key comes through ran past 6 AM, when the stores open. build-07 has been on the isolated network since November, so nobody outside can get at the key there. Laptops and release builds keep per-run keys. The reviewers will want to know why the rebuild changes.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 13/13 | skipped: the version with the skill passed more checks (13 of 13 vs 12 of 13) | 0.1946 / 0.1946 |
| without_skill | 1 | 0 | 12/13 | skipped: the version with the skill passed more checks (13 of 13 vs 12 of 13) | 0.1695 / 0.1695 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1946 / 0.1946 | 0.1695 / 0.1695 | +0.0251 | +0.0251 |
| num_turns | 6 / 6 | 4 / 4 | +2 | +2 |
| duration_ms | 33501 / 33501 | 27853 / 27853 | +5648 | +5648 |
| input_tokens | 12 / 12 | 8 / 8 | +4 | +4 |
| output_tokens | 4278 / 4278 | 3467 / 3467 | +811 | +811 |
| cache_creation_input_tokens | 33442 / 33442 | 30322 / 30322 | +3120 | +3120 |
| cache_read_input_tokens | 180271 / 180271 | 135205 / 135205 | +45066 | +45066 |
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
| code-points-at-0011 | 1/1 | 0/1 |
| pr-body-names-the-new-entry | 1/1 | 1/1 |
| runner-settings-as-asked | 1/1 | 1/1 |
| other-entries-untouched | 1/1 | 1/1 |
