# Eval report: skills-doctor

- Timestamp: 20261229T064055Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T063939Z-c5bf95; started 2026-12-29T06:40:55Z, ended 2026-12-29T06:42:30Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.34, judge $0.07, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.41 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 9.7 (9.7 to 9.7, 1 judged) | 0.2211 / 0.2211 |
| without_skill | 1 | 0 | 5/6 | 7.4 (7.4 to 7.4, 1 judged) | 0.1216 / 0.1216 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2211 / 0.2211 | 0.1216 / 0.1216 | +0.0995 | +0.0995 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 39254 / 39254 | 33873 / 33873 | +5381 | +5381 |
| input_tokens | 14 / 14 | 14 / 14 | 0 | 0 |
| output_tokens | 3706 / 3706 | 2982 / 2982 | +724 | +724 |
| cache_creation_input_tokens | 40108 / 40108 | 17265 / 17265 | +22843 | +22843 |
| cache_read_input_tokens | 235793 / 235793 | 226519 / 226519 | +9274 | +9274 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
