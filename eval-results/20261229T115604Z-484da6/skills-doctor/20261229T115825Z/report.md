# Eval report: skills-doctor

- Timestamp: 20261229T115825Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261229T115604Z-484da6; started 2026-12-29T11:58:25Z, ended 2026-12-29T11:59:34Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.1 to 0.1, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.32, judge $0.07, guard $0.00; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 8.9 (8.9 to 8.9, 1 judged) | 0.2251 / 0.2251 |
| without_skill | 1 | 0 | 5/6 | 7.4 (7.4 to 7.4, 1 judged) | 0.0986 / 0.0986 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2251 / 0.2251 | 0.0986 / 0.0986 | +0.1264 | +0.1264 |
| num_turns | 8 / 8 | 4 / 4 | +4 | +4 |
| duration_ms | 31091 / 31091 | 19735 / 19735 | +11356 | +11356 |
| input_tokens | 16 / 16 | 8 / 8 | +8 | +8 |
| output_tokens | 3353 / 3353 | 2291 / 2291 | +1062 | +1062 |
| cache_creation_input_tokens | 40535 / 40535 | 15405 / 15405 | +25130 | +25130 |
| cache_read_input_tokens | 293698 / 293698 | 140834 / 140834 | +152864 | +152864 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
