# Eval report: skills-doctor

- Timestamp: 20261224T112732Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T112523Z-cdf1b4; started 2026-12-24T11:27:32Z, ended 2026-12-24T11:28:41Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.55 to 0.55, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.39 over 4 call(s); agent $0.33, judge $0.06, guard $0.00; last agent call $0.11
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.39 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 9.2 (9.2 to 9.2, 1 judged) | 0.2126 / 0.2126 |
| without_skill | 1 | 0 | 5/6 | 7.9 (7.9 to 7.9, 1 judged) | 0.1142 / 0.1142 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2126 / 0.2126 | 0.1142 / 0.1142 | +0.0984 | +0.0984 |
| num_turns | 7 / 7 | 6 / 6 | +1 | +1 |
| duration_ms | 28560 / 28560 | 24955 / 24955 | +3605 | +3605 |
| input_tokens | 12 / 12 | 14 / 14 | -2 | -2 |
| output_tokens | 3249 / 3249 | 2781 / 2781 | +468 | +468 |
| cache_creation_input_tokens | 40085 / 40085 | 16020 / 16020 | +24065 | +24065 |
| cache_read_input_tokens | 197052 / 197052 | 222428 / 222428 | -25376 | -25376 |
| tool_errors | 0 / 0 | 1 / 1 | -1 | -1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
