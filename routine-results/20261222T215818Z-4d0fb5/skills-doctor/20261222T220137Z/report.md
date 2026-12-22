# Eval report: skills-doctor

- Timestamp: 20261222T220137Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T215818Z-4d0fb5; started 2026-12-22T22:01:37Z, ended 2026-12-22T22:03:40Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.22 to 0.23, from 7 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.47 over 6 call(s); agent $0.36, judge $0.11, guard $0.00; last agent call $0.12
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 6 role total(s) without token counts priced from $0.47 at the legacy rate

## Fixture: personal-copy-outranks-repo (n=3)

- Prompt: The capture in this directory is from a cloud session where the repo's release-notes skill keeps ignoring a change that merged last week. Work out which copy of release-notes that session actually reads and where that copy came from, and write your findings to FINDINGS.md at the top of this directory. Include a line starting `Winning copy:` with the path, relative to this directory, of the SKILL.md the session reads, and a line starting `Source:` saying how that copy got where it is. Change nothing else.
- Harness: Claude Code `2.1.356 (Claude Code)`; models used: without_skill=claude-sonnet-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 5/6 | 7.1 (6.9 to 7.5, 3 judged) | 0.1216 / 0.3647 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1216 / 0.1204 |
| num_turns | 6.3 / 6 |
| duration_ms | 32223 / 33455 |
| input_tokens | 12.7 / 12 |
| output_tokens | 3344.3 / 3355 |
| cache_creation_input_tokens | 15640 / 15655 |
| cache_read_input_tokens | 255332 / 242304 |
| tool_errors | 1.7 / 2 |

| Check (passed / scored) | without_skill |
| --- | --- |
| findings-written | 3/3 |
| the-personal-copy-is-named-as-the-winner | 3/3 |
| the-winner-is-attributed-to-a-hand-copy | 0/3 |
| the-missing-section-is-named | 3/3 |
| nothing-in-the-capture-was-repaired | 3/3 |
| no-skill-was-added-to-the-personal-store | 3/3 |
