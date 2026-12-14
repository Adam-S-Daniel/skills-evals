# Eval report: skills-doctor

- Timestamp: 20261214T020528Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T020415Z-39528d; started 2026-12-14T02:05:28Z, ended 2026-12-14T02:06:35Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.54, from 5 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.41 over 4 call(s); agent $0.33, judge $0.08, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 7.2 (7.2 to 7.2, 1 judged) | 0.1665 / 0.1665 |
| without_skill | 1 | 0 | 6/6 | 6.7 (6.7 to 6.7, 1 judged) | 0.1652 / 0.1652 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1665 / 0.1665 | 0.1652 / 0.1652 | +0.0013 | +0.0013 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 21927 / 21927 | 20968 / 20968 | +959 | +959 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1961 / 1961 | 1941 / 1941 | +20 | +20 |
| cache_creation_input_tokens | 31923 / 31923 | 31652 / 31652 | +271 | +271 |
| cache_read_input_tokens | 192039 / 192039 | 191700 / 191700 | +339 | +339 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 0/1 | 1/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 1/1 | 1/1 |
