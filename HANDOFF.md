# Evals programme: handoff and current state

## Current state

Live work is in the open [pull requests](https://github.com/Adam-S-Daniel/skills-evals/pulls)
and [issues](https://github.com/Adam-S-Daniel/skills-evals/issues).
This file restates none of their numbers.

| Question | Where the answer is |
| --- | --- |
| What the system does | [docs/how-it-works.md](docs/how-it-works.md) |
| What runs when | [docs/workflows.md](docs/workflows.md) |
| When evals run | [docs/how-it-works.md, "When evals run"](docs/how-it-works.md#when-evals-run) |
| Which models run | [evals/roster.yml](evals/roster.yml) |
| The allowance for eval runs | [evals/budget.yml](evals/budget.yml) |
| When a skill or section is kept, removed, paused or re-checked | [docs/rules.md](docs/rules.md) |
| Why it works this way | [docs/decisions/](docs/decisions/README.md) |
| The programme's strategy | `_agent-guidance` [ADR 0023](https://github.com/Adam-S-Daniel/_agent-guidance/blob/main/docs/decisions/0023-pro-max-only-claude-code-tested-codex-best-effort.md) |

The earlier status board,
[#126](https://github.com/Adam-S-Daniel/skills-evals/issues/126), is closed
and not updated. The dated session record of the programme's first weeks is in
[this file's history](https://github.com/Adam-S-Daniel/skills-evals/blob/ebe575bef8d90dfcaedd39fd3cd33317383f47c8/HANDOFF.md).

## The September 2026 hold on skill evals

Other files link to this record. It is not a current hold on adding fixtures:
see `evals/` for what exists now.

### Stopped by decision 8 (2026-09-08 01:20 UTC): "Stop adding and completing evals for specific skills"

**One exception, 2026-09-23 (Adam's call):** the skills-doctor fixture
`evals/skills-doctor/bucketed-account-store` merged as
[#173](https://github.com/Adam-S-Daniel/skills-evals/pull/173) (`7bb71b7`) and got one paid run. It is a
deliberate one-off for the skill edited under agentskills #157 and #158, not a
reopening of the lane. The run,
[35812851203](https://github.com/Adam-S-Daniel/skills-evals/actions/runs/35812851203):
`with_skill` 5/5 objective, judge 10.0, $0.46 (claude-sonnet-5, 17 turns, 91 s);
`without_skill` hit the 600 s agent timeout, so there is no delta and no
badge. Not re-run yet, with the 600 s timeout unchanged.

Epic #62 in full: no dispatch on #75, #76, #78, #83, #87 to #94 or
[cms-platform#408](https://github.com/Adam-S-Daniel/cms-platform/issues/408), nor on #79 beyond
the exception above. The real N=3 runs and `docs/skill-impact.md` entries
owed for the eight merged skill fixtures are not pursued: #82, #86, #85,
#77, #74 and #80, plus #81 and #84, whose PRs #131 and #130 merged in the
parked-PR wave on 2026-09-08. `docs/skill-impact.md`
does not exist yet. Those eight issues, and #79 (its fixture merged as the
exception; its one paid run has no delta), stay open as "merged hermetic;
real run stopped" until Adam closes them or reopens the lane. *Corrected
2026-09-30: this paragraph said #130 and #131 "stay parked as stopped" and
counted six merged fixtures.* Epic
#96 in full (the guidance fixtures #100 to #120), by Adam's answer at 02:10 on
09-08 that they count as evals for specific skills: nothing dispatched. A
consequence for the remaining guidance systematic-runs work (#99, #121, #122,
#124, #98): until a fixture lane reopens, the only guidance fixture on `main`
after #97 merges is the `evals/guidance/_delivery` canary, so those issues can
be built and tested hermetically but have nothing real to run against.
