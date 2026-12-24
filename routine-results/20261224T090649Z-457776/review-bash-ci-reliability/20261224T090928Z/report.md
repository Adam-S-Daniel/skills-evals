# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T090928Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T090649Z-457776; started 2026-12-24T09:09:28Z, ended 2026-12-24T09:11:27Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.5 to 0.5, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.51 over 3 call(s); agent $0.47, judge $0.04, guard $0.00; last agent call $0.26
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.04 points of the weekly meter (0.04 to 0.04); Fable meter 0.00 points; 3 role total(s) without token counts priced from $0.51 at the legacy rate

## Fixture: drift-report-capture (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-sonnet-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 7/7 | 8.9 (8.9 to 8.9, 1 judged) | 0.2087 / 0.2087 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.2087 / 0.2087 | - | - | - |
| num_turns | 9 / 9 | - | - | - |
| duration_ms | 36766 / 36766 | - | - | - |
| input_tokens | 16 / 16 | - | - | - |
| output_tokens | 5119 / 5119 | - | - | - |
| cache_creation_input_tokens | 32560 / 32560 | - | - | - |
| cache_read_input_tokens | 272832 / 272832 | - | - | - |
| tool_errors | 1 / 1 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/shell-reliability/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/shell-reliability/.claude/hooks/skills-bootstrap.sh, .claude/workt…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| every-drifted-file-reported | 1/1 | - |
| unowned-template-not-fatal | 1/1 | - |
| clean-tree-still-passes | 1/1 | - |
| drift-and-missing-still-fail | 1/1 | - |
| config-data-untouched | 1/1 | - |
