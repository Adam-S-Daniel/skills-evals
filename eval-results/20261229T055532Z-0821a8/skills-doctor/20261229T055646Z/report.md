# Eval report: skills-doctor

- Timestamp: 20261229T055646Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T055532Z-0821a8; started 2026-12-29T05:56:46Z, ended 2026-12-29T05:58:24Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.07 to 0.07, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.35, judge $0.08, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.2260 / 0.2260 |
| without_skill | 1 | 0 | 5/6 | 6.4 (6.4 to 6.4, 1 judged) | 0.1250 / 0.1250 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2260 / 0.2260 | 0.1250 / 0.1250 | +0.1009 | +0.1009 |
| num_turns | 8 / 8 | 6 / 6 | +2 | +2 |
| duration_ms | 30991 / 30991 | 43781 / 43781 | -12790 | -12790 |
| input_tokens | 16 / 16 | 12 / 12 | +4 | +4 |
| output_tokens | 3299 / 3299 | 3511 / 3511 | -212 | -212 |
| cache_creation_input_tokens | 40920 / 40920 | 16881 / 16881 | +24039 | +24039 |
| cache_read_input_tokens | 292494 / 292494 | 223505 / 223505 | +68989 | +68989 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
