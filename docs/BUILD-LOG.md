# Build log

Append-only. Read first, written last. One row per session.

| Date | Session | Model | Effort (source) | Minutes | Tiers passed | NOT VERIFIED | PR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-23 | 7.1 | Sonnet 5.5 (adopted draft: Fable 5.2, 15 Nov 2026) | medium (app session record) | 9 (from the timer hook start 17:07:32Z) | V1-V6 PASS | 4 | https://github.com/ampaduchris/prompts-on-trial/pull/1 |
| 2026-11-25 | 7.2 | Sonnet 5.5 (adopted draft: Fable 5.2, 15 Nov 2026) | high (app session record) | 18 (from the timer hook start 18:58:49Z) | V1-V6 PASS | 6 | https://github.com/ampaduchris/prompts-on-trial/pull/3 |
| 2026-11-25 | 7.3 | Sonnet 5.5 | high (app session record) | 23 (from the timer hook start 19:48:00Z) | V1-V6 PASS | 8 | https://github.com/ampaduchris/prompts-on-trial/pull/4 |
| 2026-12-04 | 7.4 | Opus 5.5 | high (app session record) | 10 (from the timer hook start 15:58:53Z) | V1-V6 PASS | 7 | https://github.com/ampaduchris/prompts-on-trial/pull/14 |
| 2026-12-04 | 7.5 | Sonnet 5.5 | medium (app session record) | 7 (from the timer hook start 17:09:05Z) | V1-V6 PASS | 5 | https://github.com/ampaduchris/prompts-on-trial/pull/15 |

Notes for 7.1: CI matrix Python 3.11, 3.12, 3.13 on ubuntu-24.04; versions chosen per `STANDARD.md` (minimum 3.11 up to the newest release with wheels for every dependency; there are no runtime dependencies yet). `trace.py` runs in report-only mode (DEV-006).

Notes for 7.2: PyYAML is the one runtime dependency. Inspect AI 0.3.292 sits in the `evals` dependency group, which CI does not install. The model path ran only on Inspect AI's offline mock model.

Notes for 7.3: no model was run, by owner decision. CI gains a step that installs the `evals` group and runs the runner on Inspect AI's offline mock model with canned judge replies; it calls no model.

Notes for 7.4: independent review, no code changed. 11 findings, 9 must-fix (issues 5 to 13). One GATE: REQ-021 against history H2 (finding F-01).

Notes for 7.5: review 7.4 findings closed; no model was called. Mutation testing (REQ-113) was not run.
| 2026-12-04 | 7.6 | Sonnet 5.5 | low (app session record) | 9 (from the timer hook start 17:26:20Z) | V1-V6 PASS | 7 | https://github.com/ampaduchris/prompts-on-trial/pull/16 |
| 2026-12-18 | show-1 | Opus 5.5 | medium (requested; not machine-verified) | not timed | 277 tests pass, 1 skipped; trace 0 untested MUST; GIF frames looked at | 0 | https://github.com/ampaduchris/prompts-on-trial/pull/17 |

Notes for 7.6: release preparation; no model was called. mutmut added in a `mutation` dependency group, which CI does not install.
