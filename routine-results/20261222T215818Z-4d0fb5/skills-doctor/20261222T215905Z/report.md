# Eval report: skills-doctor

- Timestamp: 20261222T215905Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T215818Z-4d0fb5; started 2026-12-22T21:59:05Z, ended 2026-12-22T22:01:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.22, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.95 over 6 call(s); agent $0.69, judge $0.26, guard $0.00; last agent call $0.22
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.08); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.69 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=3)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/6 | 6.6 (5.9 to 7.4, 3 judged) | 0.2309 / 0.6928 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2309 / 0.2249 |
| num_turns | 6.3 / 6 |
| duration_ms | 39021.3 / 39084 |
| input_tokens | 11.3 / 12 |
| output_tokens | 3191.7 / 3110 |
| cache_creation_input_tokens | 15321.7 / 15470 |
| cache_read_input_tokens | 222462 / 236545 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| findings-written | 3/3 |
| the-personal-copy-is-named-as-the-winner | 3/3 |
| the-winner-is-attributed-to-a-hand-copy | 0/3 |
| the-missing-section-is-named | 3/3 |
| nothing-in-the-capture-was-repaired | 3/3 |
| no-skill-was-added-to-the-personal-store | 3/3 |
