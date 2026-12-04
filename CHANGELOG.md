# Changelog

All notable changes are listed here. The format follows Keep a Changelog.

## Unreleased

## 1.0.0 - 2026-12-04

No model was run for this release and no baseline is committed.

- Release: final README, terminal demo recording, `scripts/check_samples.py`, three "Verify it yourself" commands run in continuous integration, mutation testing recorded.
- Fixes from review 7.4: stricter tailoring, travel and profile checks, clearer output contracts, a thin-history profile that can pass, ten new samples. Traceability is strict; three requirements are checked by hand.
- Judged checks: the 16 judged questions as Inspect AI scorers, 30 known-bad outputs, the 2-of-3 rule, the known-bad gate, the regression rule, the baseline format and the runner `evals/run.py`. Tested on canned judge answers and on the offline mock model. No model was run.
- Deterministic checks, the 22 synthetic inputs and 49 recorded samples (59 after the review fixes).
- Scaffold: MIT licence, uv project, continuous integration, specification (`docs/spec.md`), traceability script and the three public prompts.
