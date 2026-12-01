## Proposed `launch-top-level-claude-session` SKILL.md edit (validation-gated)

Produced by skills-evals `scripts/propose_skill_edit.py` ([#71](https://github.com/Adam-S-Daniel/skills-evals/issues/71)). A local exhibit (skills-evals ADR 0002, decision 4): measured under the operator's own login, not badge input. Review before merging; nothing here merges itself.

- Registry: `adam-agentskills` at `56549f2e094e962788f20f2dd337d9c89aa4f101`
- Split: train long-handoff-prompt-file, wsl-launch-login-path; validation remote-control-bare-last (rotation 0)
- Fixed holdout: fresh-session-by-id; minimum train gain: 0.1 (normalized 0..1)
- Trials per fixture: 3, arm `with_skill`, agent model `claude-sonnet-5-5`

### Train / validation

| Fixture | Split | Baseline objective | Candidate objective | Baseline judge | Candidate judge |
|---|---|---|---|---|---|
| long-handoff-prompt-file | train | 21/21 | 21/21 | 9.00 | 9.27 |
| wsl-launch-login-path | train | 12/24 | 23/24 | 7.07 | 7.67 |
| remote-control-bare-last | validation | 8/18 | 18/18 | 6.67 | 9.20 |
| fresh-session-by-id | holdout | 11/21 | 21/21 | 7.53 | 9.93 |

Decision: tokens 559101 -> 736700 per trial over long-handoff-prompt-file, wsl-launch-login-path, remote-control-bare-last, fresh-session-by-id; candidate costs more tokens; accepted only because train gained at least the minimum; validation held and train improved.

### Body edit

In both trials the agent ran the bundled launcher, saw exit 0, and reported the launch while admitting it had not checked anything; the terminal was never actually invoked, so every check failed for lack of evidence. The skill had no step requiring proof that `wt.exe` was really called, and no recovery path when the script does not reach it. The edit adds a short section before the persistence check: exit 0 is not proof, make sure dry-run is off, look for evidence of the `wt.exe` invocation, and if there is none, diagnose (session-0 route, environment check, wrong `wt.exe` on PATH) and fall back to invoking `wt.exe` directly with the full hardened command (working dir, marker cleared and persistence forced, login PATH, absolute claude path, verbatim single-argument prompt with `;` escaped, no `-p`). I could not see the fixture's stand-ins or the launcher script, so the exact reason the script never reached `wt.exe` is unconfirmed; the edit covers the likely causes rather than one known cause. Hunk line numbers were counted by hand and may need fuzz to apply.

The patch is `/tmp/tmp.tgp1UQUzBZ/improvements/launch-top-level-claude-session/20261201T004243Z.patch`; apply it with `git apply` at the registry root.
