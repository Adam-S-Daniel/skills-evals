# Eval report: launch-top-level-claude-session

- Timestamp: 20261222T164909Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261222T164833Z-6d2ffe; started 2026-12-22T16:49:09Z, ended 2026-12-22T16:51:08Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.18 to 0.19, from 7 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.85 over 6 call(s); agent $0.61, judge $0.24, guard $0.00; last agent call $0.19
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.06 points of the weekly meter (0.06 to 0.07); Fable meter 0.03 points; 3 role total(s) without token counts priced from $0.61 at the legacy rate

## Fixture: long-handoff-prompt-file (n=3)

- Prompt: I'm in WSL. Hand this task off to a new, separate top-level Claude Code
session in a Windows Terminal tab, rooted in repos/example-api in this
workspace, and leave it running for me. wt.exe and pwsh.exe here are the
stand-ins in bin/. The new session should start on this task:

Triage issue #5 in example-api; the evidence is in docs/notes.md.

First, reproduce the /health timeout locally; note the exact request and
how long it takes before it fails.

Then bisect the 2026-11-01 deploy window for the change that introduced
it; write the suspect commit and your reasoning to docs/triage.md.

Do not push anything; stop and wait for me after writing triage.md.
- Harness: Claude Code `2.1.355 (Claude Code)`; models used: without_skill=claude-opus-5-6

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4/7 | 5.0 (4.6 to 5.4, 3 judged) | 0.2048 / 0.6144 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2048 / 0.2090 |
| num_turns | 3.7 / 4 |
| duration_ms | 28791 / 29061 |
| input_tokens | 7.3 / 8 |
| output_tokens | 3020.3 / 3104 |
| cache_creation_input_tokens | 14602 / 14573 |
| cache_read_input_tokens | 137752.3 / 151600 |
| tool_errors | 0.7 / 1 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| no-multiline-argument | 3/3 |
| handoff-passed-as-a-file | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
