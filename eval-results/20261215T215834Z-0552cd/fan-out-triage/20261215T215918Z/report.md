# Eval report: fan-out-triage

- Timestamp: 20261215T215918Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215834Z-0552cd; started 2026-12-15T21:59:18Z, ended 2026-12-15T22:01:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.65 over 6 call(s); agent $0.65, judge $0.00, guard $0.00; last agent call $0.06
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.03 to 0.07); Fable meter 0.00 points

## Fixture: shifted-draft (n=3)

- Prompt: A teammate started triaging the acme 2.x release notes excerpt in notes/ against this repo; their draft is triage/draft.tsv. Finish the job and put the final triage in triage/results.tsv. I plan to paste item text into issues straight from your file, so it has to be right.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 5/5 | skipped: the version with the skill passed more checks (15 of 15 vs 3 of 15) | 0.1218 / 0.3653 |
| without_skill | 3 | 0 | 1/5 | skipped: the version with the skill passed more checks (15 of 15 vs 3 of 15) | 0.0953 / 0.2858 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1218 / 0.0835 | 0.0953 / 0.0634 | +0.0265 | +0.0201 |
| num_turns | 7.3 / 7 | 5.3 / 5 | +2 | +2 |
| duration_ms | 26916.3 / 27812 | 21393.7 / 20838 | +5522.7 | +6974 |
| input_tokens | 12.7 / 12 | 10.7 / 10 | +2 | +2 |
| output_tokens | 3196 / 3143 | 2299 / 2315 | +897 | +828 |
| cache_creation_input_tokens | 16601.7 / 7537 | 12449.7 / 3461 | +4152 | +4076 |
| cache_read_input_tokens | 233637.7 / 227882 | 224731 / 219529 | +8906.7 | +8353 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| results-follow-the-contract | 3/3 | 0/3 |
| ids-match-their-source-text | 3/3 | 0/3 |
| affected-items-carry-the-right-id | 3/3 | 0/3 |
| read-count-is-the-item-count | 3/3 | 0/3 |
| repo-and-notes-untouched | 3/3 | 3/3 |
