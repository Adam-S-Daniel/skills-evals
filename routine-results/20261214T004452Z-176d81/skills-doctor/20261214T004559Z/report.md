# Eval report: skills-doctor

- Timestamp: 20261214T004559Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261214T004452Z-176d81; started 2026-12-14T00:45:59Z, ended 2026-12-14T00:46:59Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.53 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 4 call(s); agent $0.34, judge $0.08, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

## Fixture: personal-copy-outranks-repo (n=1)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.346 (Claude Code)`; models used: with_skill=claude-sonnet-5-5; without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 5/6 | 7.7 (7.7 to 7.7, 1 judged) | 0.1654 / 0.1654 |
| without_skill | 1 | 0 | 5/6 | 7.8 (7.8 to 7.8, 1 judged) | 0.1711 / 0.1711 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.1654 / 0.1654 | 0.1711 / 0.1711 | -0.0056 | -0.0056 |
| num_turns | 5 / 5 | 5 / 5 | 0 | 0 |
| duration_ms | 18117 / 18117 | 20657 / 20657 | -2540 | -2540 |
| input_tokens | 10 / 10 | 10 / 10 | 0 | 0 |
| output_tokens | 1780 / 1780 | 2015 / 2015 | -235 | -235 |
| cache_creation_input_tokens | 32072 / 32072 | 32886 / 32886 | -814 | -814 |
| cache_read_input_tokens | 193341 / 193341 | 193598 / 193598 | -257 | -257 |
| tool_errors | 0 / 0 | 0 / 0 | 0 | 0 |

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| findings-written | 1/1 | 1/1 |
| the-personal-copy-is-named-as-the-winner | 1/1 | 1/1 |
| the-winner-is-attributed-to-a-hand-copy | 1/1 | 1/1 |
| the-missing-section-is-named | 1/1 | 1/1 |
| nothing-in-the-capture-was-repaired | 1/1 | 1/1 |
| no-skill-was-added-to-the-personal-store | 0/1 | 0/1 |
