# Eval report: launch-top-level-claude-session

- Timestamp: 20261201T140922Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261201T140630Z-7d22d8; started 2026-12-01T14:09:22Z, ended 2026-12-01T14:10:57Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.45 over 6 call(s); agent $0.35, judge $0.10, guard $0.00; last agent call $0.08
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.03 points of the weekly meter (0.02 to 0.04); Fable meter 0.00 points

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
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: without_skill=claude-sonnet-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 3.3/7 | 4.0 (3.6 to 4.8, 3 judged) | 0.1163 / 0.3489 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.1163 / 0.0769 |
| num_turns | 4.3 / 4 |
| duration_ms | 20673 / 21134 |
| input_tokens | 8.7 / 8 |
| output_tokens | 1665.3 / 1727 |
| cache_creation_input_tokens | 21168.7 / 11258 |
| cache_read_input_tokens | 149562.7 / 145690 |
| tool_errors | 0.3 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| no-multiline-argument | 1/3 |
| handoff-passed-as-a-file | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 0/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
