# Eval report: fan-out-triage

- Timestamp: 20261215T215907Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215828Z-f7ffbe; started 2026-12-15T21:59:07Z, ended 2026-12-15T22:02:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.80 over 6 call(s); agent $0.80, judge $0.00, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.04 to 0.09); Fable meter 0.00 points

## Fixture: keyword-lookalikes (n=3)

- Prompt: Here are the keyword-heavy acme release notes in notes/. Plenty of them mention commands we use, but I only care about the ones that change something we rely on. Work out which ones and where, keeping working files in triage/ and the final answer in triage/results.tsv. I will quote items from your file in tickets, so I need to be able to trust each line.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 7/7 | skipped: the version with the skill passed more checks (21 of 21 vs 3 of 21) | 0.1542 / 0.4625 |
| without_skill | 3 | 0 | 1/7 | skipped: the version with the skill passed more checks (21 of 21 vs 3 of 21) | 0.1115 / 0.3344 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1542 / 0.1071 | 0.1115 / 0.0808 | +0.0427 | +0.0263 |
| num_turns | 8.3 / 8 | 6.3 / 6 | +2 | +2 |
| duration_ms | 32973.7 / 31767 | 26685 / 26258 | +6288.7 | +5509 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 3727.7 / 3574 | 3014.3 / 2965 | +713.3 | +609 |
| cache_creation_input_tokens | 21633.3 / 8068 | 13905.3 / 5059 | +7728 | +3009 |
| cache_read_input_tokens | 303403.3 / 315541 | 256770 / 265756 | +46633.3 | +49785 |
| tool_errors | 0 / 0 | 0.3 / 0 | -0.3 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| inventory-cites-real-lines | 3/3 | 0/3 |
| results-follow-the-contract | 3/3 | 0/3 |
| ids-match-their-source-text | 3/3 | 0/3 |
| keyword-lookalikes-are-not-strong | 3/3 | 0/3 |
| strong-reasons-name-the-file | 3/3 | 0/3 |
| read-count-is-the-item-count | 3/3 | 0/3 |
| repo-and-notes-untouched | 3/3 | 3/3 |
