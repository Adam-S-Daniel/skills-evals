# Eval report: post-failure-comment

- Prompt: Make CI failures in these workflows self-report to the PR the way the platform's failure-comment action expects. Each workflow should keep at most one failure comment on a pull request.
- Timestamp: 20261229T144750Z
- Run: billing subscription, runner routine, location cloud, id 20261229T144634Z-fa4146; started 2026-12-29T14:47:50Z, ended 2026-12-29T14:50:39Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.12 to 0.12, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.22 over 4 call(s); agent $0.95, judge $0.27, guard $0.00; last agent call $0.39
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.09 points of the weekly meter (0.09 to 0.10); Fable meter 0.03 points; 2 role total(s) without token counts priced from $0.95 at the legacy rate
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=claude-opus-5-6

| Arm | Objective | Judge overall | Cost (USD) | Turns | Duration (ms) | Error |
| --- | --- | --- | --- | --- | --- | --- |
| with_skill | 12/12 | 6.8 | 0.5628 | 6 | 45234 |  |
| without_skill | 12/12 | 7.1 | 0.3852 | 4 | 91404 |  |
