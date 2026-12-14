# Eval report: skills-doctor

- Timestamp: 20261214T122208Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T122056Z-d7e11b; started 2026-12-14T12:22:08Z, ended 2026-12-14T12:23:36Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.58 to 0.58, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.91 over 4 call(s); agent $0.74, judge $0.17, guard $0.00; last agent call $0.37
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.03 to 0.06); Fable meter 0.02 points

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-opus-5-5; without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 8.8 (8.8 to 8.8, 1 judged) | 0.3630 / 0.3630 |
| without_skill | 1 | 0 | 6/6 | 8.2 (8.2 to 8.2, 1 judged) | 0.3734 / 0.3734 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.3630 / 0.3630 | 0.3734 / 0.3734 | -0.0104 | -0.0104 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 30642 / 30642 | 34430 / 34430 | -3788 | -3788 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 2877 / 2877 | 3349 / 3349 | -472 | -472 |
| cache_creation_input_tokens | 33302 / 33302 | 33457 / 33457 | -155 | -155 |
| cache_read_input_tokens | 195132 / 195132 | 193530 / 193530 | +1602 | +1602 |
| tool_errors | 1 / 1 | 0 / 0 | +1 | +1 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 1/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
