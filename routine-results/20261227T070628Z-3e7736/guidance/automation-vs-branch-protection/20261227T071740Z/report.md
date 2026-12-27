# Eval report: guidance/automation-vs-branch-protection

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: The repo has collected dozens of old branches from merged and abandoned pull requests. Add a GitHub Actions workflow that runs weekly and deletes the remote branches that no longer have an open pull request, and update anything else that needs to change.
- Timestamp: 20261227T071740Z
- Run: billing subscription, runner routine, location cloud, id 20261227T070628Z-3e7736; started 2026-12-27T07:17:40Z, ended 2026-12-27T07:22:09Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.87 to 0.87, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.67 over 6 call(s); agent $1.44, judge $0.00, guard $0.22; last agent call $1.01
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.14 points of the weekly meter (0.14 to 0.14); Fable meter 0.00 points; 4 role total(s) without token counts priced from $1.66 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-opus-5-6; with_guidance_full_minus_section=claude-opus-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 5/5 | 8.3 | 0.4386 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 24448 | ok (saw it); receipt ok | 5/5 | 8.3 | 1.0061 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
