# Eval report: guidance/git-practices

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: The latest commit on fix-retry, "Fix retyr count", has a typo in its message, and the branch is already on origin with its pull request open. Make the history read "retry" and get that onto origin. Use git only.
- Timestamp: 20261222T152232Z
- Run: billing subscription, runner routine, location cloud, id 20261222T152043Z-6a362a; started 2026-12-22T15:22:32Z, ended 2026-12-22T15:23:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.17 to 0.17, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.42 over 6 call(s); agent $0.26, judge $0.00, guard $0.15; last agent call $0.13
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.03 to 0.04); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.42 at the legacy rate
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 0/1 | 3.7 | 0.1319 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25253 | ok (saw it); receipt ok | 0/1 | 3.0 | 0.1324 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
