# Eval report: workflow-path-audit

- Timestamp: 20261227T154045Z
- Trials per arm: 1
- Run: billing subscription, runner routine, location cloud, id 20261227T153941Z-a4c8d4; started 2026-12-27T15:40:45Z, ended 2026-12-27T15:44:01Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.89 to 0.89, from 3 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $1.33 over 3 call(s); agent $1.18, judge $0.15, guard $0.00; last agent call $0.50
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.10 points of the weekly meter (0.10 to 0.11); Fable meter 0.02 points; 2 role total(s) without token counts priced from $1.18 at the legacy rate

## Fixture: duplicate-required-reporter (n=1)

- Prompt: Docs-only PRs on this repo sometimes merge before e2e has actually run, and I've seen a PR that touches docs and code go green on the e2e check from something that isn't the real run. Make docs-only and mixed PRs report the e2e check properly, and don't make docs-only PRs wait on the browser tests.
- Harness: Claude Code `2.1.358 (Claude Code)`; models used: with_skill=claude-opus-5-6; without_skill=none recorded

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| with_skill | 1 | 0 | 8/8 | 8.8 (8.8 to 8.8, 1 judged) | 0.6790 / 0.6790 |
| without_skill | 1 | 1 | - | - | -; 1 unknown |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did; delta is with_skill minus without_skill):

| Metric (mean / median) | with_skill | without_skill | Delta mean | Delta median |
| --- | --- | --- | --- | --- |
| cost_usd | 0.6790 / 0.6790 | - | - | - |
| num_turns | 10 / 10 | - | - | - |
| duration_ms | 82926 / 82926 | - | - | - |
| input_tokens | 16 / 16 | - | - | - |
| output_tokens | 7977 / 7977 | - | - | - |
| cache_creation_input_tokens | 57487 / 57487 | - | - | - |
| cache_read_input_tokens | 297743 / 297743 | - | - | - |
| tool_errors | 1 / 1 | - | - | - |

Errored trials are counted in n and excluded from score means; known costs from all trials are counted:

- without_skill trial 1: agent_wrote_agent_config: the agent wrote $CLAUDE_CONFIG_DIR/plugins/plugin-directory-cache-v2.json.tmp.f9b81e8c

| Check (passed / scored) | with_skill | without_skill |
| --- | --- | --- |
| one-unfiltered-reporter | 1/1 | - |
| docs-only-reports-and-skips-real-work | 1/1 | - |
| mixed-change-runs-real-work | 1/1 | - |
| source-only-runs-real-work | 1/1 | - |
| workflows-still-parse | 1/1 | - |
| event-only-workflows-unfiltered | 1/1 | - |
| rules-left-alone | 1/1 | - |
| project-files-unchanged | 1/1 | - |
