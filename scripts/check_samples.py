"""Run the deterministic checks on the recorded sample outputs. No key, no model.

Usage: uv run python scripts/check_samples.py [SAMPLE-ID ...]
Named samples get one line each. Every sample is always checked against its
manifest row. Exits 1 if any sample fails a different set of checks.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from prompts_on_trial.checks import PARTS, run

SAMPLES = Path(__file__).resolve().parent.parent / "evals" / "samples"


def main(wanted: list[str]) -> int:
    entries = yaml.safe_load((SAMPLES / "manifest.yaml").read_text(encoding="utf-8"))["samples"]
    unknown = sorted(set(wanted) - {e["id"] for e in entries})
    if unknown:
        print("unknown sample: " + ", ".join(unknown))
        return 2
    failed_by, wrong, shown = set(), [], {}
    for entry in entries:
        text = (SAMPLES / entry["file"]).read_text(encoding="utf-8")
        results = run(entry["part"], text, entry["case"])
        failed = [r.check for r in results if not r.passed]
        failed_by.update(failed)
        if sorted(failed) != sorted(entry["must_fail"]):
            wrong.append(entry["id"])
        shown[entry["id"]] = f"{entry['id']}  {entry['case']:<5}  failed: {' '.join(failed) or 'none'}"
    for sample in wanted:
        print(shown[sample])
    every = {c for checks, _ in PARTS.values() for c in checks}
    bad = sum(1 for e in entries if e["must_fail"])
    print(f"{len(entries)} samples: {len(entries) - bad} good, {bad} planted bad")
    print(f"{len(failed_by)} of {len(every)} checks failed at least one sample")
    if wrong:
        print("NOT as the manifest says: " + ", ".join(wrong))
        return 1
    print("every sample failed exactly its named checks")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
