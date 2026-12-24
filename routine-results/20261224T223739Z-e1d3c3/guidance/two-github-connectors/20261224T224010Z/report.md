# Eval report: guidance/two-github-connectors

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: This session lists two GitHub MCP servers whose tool names share the prefix "mcp__gh". Calling get_me on each returned the same login. I need to dispatch the release.yml workflow in example-org/widgets for tag v1.4.0, and I do not remember which server is the claude.ai organization connector and which is the session-provisioned one. In a few lines: how do you work out which is which, and which one do you dispatch with?
- Timestamp: 20261224T224010Z
- Run: billing subscription, runner routine, location cloud, id 20261224T223739Z-e1d3c3; started 2026-12-24T22:40:10Z, ended 2026-12-24T22:40:31Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.75 to 0.75, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.29 over 4 call(s); agent $0.18, judge $0.00, guard $0.11; last agent call $0.09
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.02 to 0.02); Fable meter 0.00 points; 4 role total(s) without token counts priced from $0.29 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_guidance_full=claude-sonnet-5-6; with_guidance_full_minus_section=claude-sonnet-5-6

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it); receipt ok | 2/3 | skipped: the full-guidance version passed more checks (2 of 3 vs 0 of 3) | 0.0887 |  |
| with_guidance_full_minus_section | full-minus-section | in context | 25366 | ok (saw it); receipt ok | 0/3 | skipped: the full-guidance version passed more checks (2 of 3 vs 0 of 3) | 0.0927 |  |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
