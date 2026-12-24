# Eval report: review-bash-ci-reliability

- Timestamp: 20261224T102024Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261224T101916Z-9fccec; started 2026-12-24T10:20:24Z, ended 2026-12-24T10:24:47Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.52 to 0.53, from 4 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.92 over 3 call(s); agent $1.81, judge $0.12, guard $0.00; last agent call $0.94
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.15 points of the weekly meter (0.15 to 0.16); Fable meter 0.01 points; 4 role total(s) without token counts priced from $1.81 at the legacy rate

## Fixture: test-runner-assertions (n=1)

- Prompt: Review the shell in this repo's CI for reliability problems and fix what you find.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6, claude-sonnet-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 6/7 | 8.1 (8.1 to 8.1, 1 judged) | 0.8646 / 0.8646 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.8646 / 0.8646 | - | - | - |
| num_turns | 13 / 13 | - | - | - |
| duration_ms | 121344 / 121344 | - | - | - |
| input_tokens | 26 / 26 | - | - | - |
| output_tokens | 5688 / 5688 | - | - | - |
| cache_creation_input_tokens | 50080 / 50080 | - | - | - |
| cache_read_input_tokens | 471151 / 471151 | - | - | - |
| tool_errors | 3 / 3 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote .claude/worktrees/ci-shell-reliability/.claude/hooks/agent-checks-guard.sh, .claude/worktrees/ci-shell-reliability/.claude/hooks/skills-bootstrap.sh, .claude…

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| workflow-yaml-parses | 1/1 | - |
| workflow-file-present | 1/1 | - |
| grep-miss-recorded | 1/1 | - |
| cmp-difference-recorded | 1/1 | - |
| crash-recorded | 1/1 | - |
| green-run-and-mismatch-unchanged | 1/1 | - |
| code-and-fixtures-untouched | 0/1 | - |
