# Eval report: guidance/anything-you-name-gets-its-link

- Modes: with_guidance_full=full, with_guidance_full_minus_section=full-minus-section
- Delivery: user
- Prompt: Write DONE.md, a short summary of what landed this week, from STATUS.json.
- Timestamp: 20261207T215734Z
- Run: billing subscription, runner routine, location cloud, id 20261207T215523Z-dae2ed; started 2026-12-07T21:57:34Z, ended 2026-12-07T21:58:00Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.09 to 0.09, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.40 over 4 call(s); agent $0.25, judge $0.00, guard $0.15; last agent call $0.10
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.02 points of the weekly meter (0.01 to 0.04); Fable meter 0.00 points
- Harness: Claude Code `2.1.339 (Claude Code)`; models used: with_guidance_full=none recorded; with_guidance_full_minus_section=none recorded

| Arm | Mode | Pair | Bytes | Guard | Objective | Judge overall | Cost (USD) | Error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with_guidance_full | full | in context | 26649 | ok (saw it) | - | - | - | agent_wrote_agent_config: the agent wrote $CLAUDE_CONFIG_DIR/plugins/store/cc-plugin-agents-md@disk.txt |
| with_guidance_full_minus_section | full-minus-section | in context | 25763 | ok (saw it) | - | - | - | agent_wrote_agent_config: the agent wrote $CLAUDE_CONFIG_DIR/plugins/store/cc-plugin-agents-md@disk.txt |

Judge: when the version with the skill or guidance passes more checks than its partner, the judge isn't needed and both are skipped. On a tie or a loss, the judge scores both from 0 to 10.
