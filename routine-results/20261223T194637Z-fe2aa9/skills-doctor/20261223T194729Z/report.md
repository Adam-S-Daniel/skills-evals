# Eval report: skills-doctor

- Timestamp: 20261223T194729Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261223T194637Z-fe2aa9; started 2026-12-23T19:47:29Z, ended 2026-12-23T19:49:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.3 to 0.3, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.43 over 4 call(s); agent $0.37, judge $0.07, guard $0.00; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.03); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.43 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.357 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 9.4 (9.4 to 9.4, 1 judged) | 0.2321 / 0.2321 |
| without_skill | 1 | 0 | 5/6 | 6.9 (6.9 to 6.9, 1 judged) | 0.1330 / 0.1330 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2321 / 0.2321 | 0.1330 / 0.1330 | +0.0991 | +0.0991 |
| num_turns | 8 / 8 | 7 / 7 | +1 | +1 |
| duration_ms | 33437 / 33437 | 40406 / 40406 | -6969 | -6969 |
| input_tokens | 16 / 16 | 14 / 14 | +2 | +2 |
| output_tokens | 3826 / 3826 | 3594 / 3594 | +232 | +232 |
| cache_creation_input_tokens | 41084 / 41084 | 17559 / 17559 | +23525 | +23525 |
| cache_read_input_tokens | 294761 / 294761 | 267786 / 267786 | +26975 | +26975 |
| tool_errors | 0 / 0 | 2 / 2 | -2 | -2 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 0/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
