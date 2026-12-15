# Eval report: fan-out-triage

- Timestamp: 20261215T215918Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261215T215839Z-191ce5; started 2026-12-15T21:59:18Z, ended 2026-12-15T22:02:25Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.33 to 0.33, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.72 over 6 call(s); agent $0.72, judge $0.00, guard $0.00; last agent call $0.07
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.08); Fable meter 0.00 points

## Fixture: three-files (n=3)

- Prompt: We just upgraded the acme CLI across three minor versions and the release notes are in notes/ (one file per version). Work out which items affect this repo and where. Use triage/ for working files and write the combined result to triage/results.tsv. It is a lot of text, so split it up however makes sense, and I want to be able to check each answer against the notes.
- Harness: Claude Code `2.1.348 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 3 | 0 | 7/7 | skipped: the version with the skill passed more checks (21 of 21 vs 3 of 21) | 0.1283 / 0.3848 |
| without_skill | 3 | 0 | 1/7 | skipped: the version with the skill passed more checks (21 of 21 vs 3 of 21) | 0.1108 / 0.3324 |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1283 / 0.0932 | 0.1108 / 0.0684 | +0.0175 | +0.0247 |
| num_turns | 7 / 7 | 4.3 / 4 | +2.7 | +3 |
| duration_ms | 30042.7 / 30709 | 26784 / 25467 | +3258.7 | +5242 |
| input_tokens | 13.3 / 14 | 8.7 / 8 | +4.7 | +6 |
| output_tokens | 3644.3 / 3801 | 3454.7 / 3143 | +189.7 | +658 |
| cache_creation_input_tokens | 16745.7 / 7769 | 14488.3 / 4830 | +2257.3 | +2939 |
| cache_read_input_tokens | 248060 / 245356 | 182836 / 176825 | +65224 | +68531 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| inventory-cites-real-lines | 3/3 | 0/3 |
| one-chunk-file-per-source | 3/3 | 0/3 |
| results-follow-the-contract | 3/3 | 0/3 |
| ids-match-their-source-text | 3/3 | 0/3 |
| affected-items-found-and-decoys-not-strong | 3/3 | 0/3 |
| read-count-is-the-item-count | 3/3 | 0/3 |
| repo-and-notes-untouched | 3/3 | 3/3 |
