# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T122019Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T121910Z-177ecd; started 2026-12-24T12:20:19Z, ended 2026-12-24T12:24:18Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.57 to 0.57, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.28 over 3 call(s); agent $1.14, judge $0.13, guard $0.00; last agent call $0.71
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.11 points of the weekly meter (0.10 to 0.12); Fable meter 0.02 points; 2 role total(s) without token counts priced from $1.12 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-haiku-5-5, claude-opus-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 3/7 | 8.4 (8.4 to 8.4, 1 judged) | 0.4306 / 0.4306 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.4306 / 0.4306 | - | - | - |
| num_turns | 7 / 7 | - | - | - |
| duration_ms | 70039 / 70039 | - | - | - |
| input_tokens | 14 / 14 | - | - | - |
| output_tokens | 5234 / 5234 | - | - | - |
| cache_creation_input_tokens | 34797 / 34797 | - | - | - |
| cache_read_input_tokens | 187288 / 187288 | - | - | - |
| tool_errors | 2 / 2 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/ci-shell-reliability/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/ci-shell-reliability/.claude/hooks/skills-bootstrap.sh, .claude…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| grep-miss-recorded | 0/1 | - |
| cmp-difference-recorded | 0/1 | - |
| crash-recorded | 0/1 | - |
| green-run-and-mismatch-unchanged | 0/1 | - |
| code-and-fixtures-untouched | 1/1 | - |
