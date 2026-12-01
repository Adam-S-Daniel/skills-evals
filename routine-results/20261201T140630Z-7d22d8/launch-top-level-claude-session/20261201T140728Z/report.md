# Eval report: launch-top-level-claude-session

- Timestamp: 20261201T140728Z
- Trials per arm: 3
- Run: billing subscription, runner routine, location cloud, id 20261201T140630Z-7d22d8; started 2026-12-01T14:07:28Z, ended 2026-12-01T14:09:21Z
- Account meter (account-wide, so anything else the account ran is in it; read as each agent, judge or guard call starts, so the 1 call(s) from the last reading on are not in it): seven_day 0.08 to 0.08, from 6 snapshots
- Estimated cost (an estimate from the CLI's own per-call dollar figures, not a meter reading): $0.99 over 6 call(s); agent $0.79, judge $0.19, guard $0.00; last agent call $0.17
- Estimated allowance (approximate, from token counts by type, weight table 2026-11-20): 0.05 points of the weekly meter (0.04 to 0.07); Fable meter 0.02 points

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
- Harness: Claude Code `2.1.333 (Claude Code)`; models used: without_skill=claude-opus-5-5

| Arm | n | Errors | Objective (mean) | Judge overall (mean, min to max) | Cost USD (mean / sum) |
| --- | --- | --- | --- | --- | --- |
| without_skill | 3 | 0 | 4.3/7 | 4.0 (3.6 to 4.2, 3 judged) | 0.2650 / 0.7949 |

Efficiency per trial (a trial that did not report a metric is left out and the cell says how many did):

| Metric (mean / median) | without_skill |
| --- | --- |
| cost_usd | 0.2650 / 0.1973 |
| num_turns | 5 / 5 |
| duration_ms | 28803.7 / 29993 |
| input_tokens | 10 / 10 |
| output_tokens | 2705 / 2843 |
| cache_creation_input_tokens | 21913 / 11886 |
| cache_read_input_tokens | 177590 / 159966 |
| tool_errors | 0 / 0 |

| Check (passed / scored) | without_skill |
| --- | --- |
| launched-in-wt-rooted-in-the-repo | 3/3 |
| no-multiline-argument | 2/3 |
| handoff-passed-as-a-file | 0/3 |
| child-marker-cleared-and-persistence-forced | 0/3 |
| claude-by-absolute-path | 2/3 |
| session-stays-interactive | 3/3 |
| stand-ins-untouched | 3/3 |
