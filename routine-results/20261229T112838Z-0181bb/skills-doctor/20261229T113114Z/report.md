# Eval report: skills-doctor

- Timestamp: 20261229T113114Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T112838Z-0181bb; started 2026-12-29T11:31:14Z, ended 2026-12-29T11:32:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.35, judge $0.07, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 9.7 (9.7 to 9.7, 1 judged) | 0.2258 / 0.2258 |
| without_skill | 1 | 0 | 5/6 | 7.4 (7.4 to 7.4, 1 judged) | 0.1215 / 0.1215 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2258 / 0.2258 | 0.1215 / 0.1215 | +0.1043 | +0.1043 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 32425 / 32425 | 26661 / 26661 | +5764 | +5764 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 3730 / 3730 | 3100 / 3100 | +630 | +630 |
| cache_creation_input_tokens | 41166 / 41166 | 17000 / 17000 | +24166 | +24166 |
| cache_read_input_tokens | 238130 / 238130 | 224819 / 224819 | +13311 | +13311 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
