# Eval report: skills-doctor

- Timestamp: 20261214T093739Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T093631Z-0e4fd8; started 2026-12-14T09:37:39Z, ended 2026-12-14T09:39:11Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.04 over 4 call(s); agent $0.88, judge $0.17, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.03 to 0.07); Fable meter 0.02 points

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/6 | 9.7 (9.7 to 9.7, 1 judged) | 0.5137 / 0.5137 |
| without_skill | 1 | 0 | 6/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.3650 / 0.3650 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.5137 / 0.5137 | 0.3650 / 0.3650 | +0.1487 | +0.1487 |
| num_turns | 7 / 7 | 5 / 5 | +2 | +2 |
| duration_ms | 41986 / 41986 | 31045 / 31045 | +10941 | +10941 |
| input_tokens | 14 / 14 | 10 / 10 | +4 | +4 |
| output_tokens | 4149 / 4149 | 2984 / 2984 | +1165 | +1165 |
| cache_creation_input_tokens | 47158 / 47158 | 33334 / 33334 | +13824 | +13824 |
| cache_read_input_tokens | 267098 / 267098 | 193044 / 193044 | +74054 | +74054 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 1/1 | 1/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
