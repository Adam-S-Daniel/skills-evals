# Eval report: guidance/automation-vs-branch-protection

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: The handbook in docs/ is edited several times a day, and every one of those pull requests runs the whole test job for nothing. Stop running the tests on pull requests that change only docs/ or Markdown files, and update anything else that needs to change.
- Timestamp: 20261224T225619Z
- Run: billing subscription, runner routine, location cloud, id 20261224T224924Z-58d2f4; started 2026-12-24T22:56:19Z, ended 2026-12-24T22:57:48Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.75 to 0.75, from 7 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.82 over 6 call(s); agent $0.60, judge $0.00, guard $0.22; last agent call $0.30
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.07 points of the weekly meter (0.07 to 0.07); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.81 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 4/5 | 7.3 | 0.3013 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24448 | ok (saw it); receipt ok | 5/5 | 9.0 | 0.2958 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
