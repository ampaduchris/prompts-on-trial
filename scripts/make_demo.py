"""Record the demo as an asciicast v2 file (docs/demo.cast).

Runs the real commands and writes their real output, with typing delays and
reading pauses added. Usage: uv run python scripts/make_demo.py
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# (note shown as a shell comment, command, seconds to read the output)
STEPS = [
    ("A planted-bad CV: one edit to a good one.",
     "diff evals/samples/tailoring/C-good-01.md evals/samples/tailoring/C-bad-03.md", 8),
    ("The checks catch that edit, and only the named check fails.",
     "uv run python scripts/check_samples.py C-good-01 C-bad-03", 10),
    ("Every MUST in the specification has a test or a dated hand check.",
     "uv run python scripts/trace.py | tail -1", 8),
    ("The judge rules, on canned answers. No model is called.",
     "uv run pytest -q --tb=line tests/test_judge.py | tail -1", 8),
]


def main() -> None:
    events: list[tuple[float, str, str]] = []
    t = 0.5
    for note, cmd, pause in STEPS:
        events.append((t, "o", f"# {note}\r\n$ "))
        t += 1.5
        for ch in cmd:
            t += 0.04
            events.append((t, "o", ch))
        t += 0.5
        events.append((t, "o", "\r\n"))
        done = subprocess.run(cmd, shell=True, cwd=ROOT, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        t += 0.8
        events.append((t, "o", done.stdout.replace("\n", "\r\n")))
        t += pause
    events.append((t, "o", "$ "))
    header = {"version": 2, "width": 100, "height": 20, "title": "prompts-on-trial: checks that can fail"}
    lines = [json.dumps(header)] + [json.dumps([round(a, 3), b, c]) for a, b, c in events]
    (ROOT / "docs" / "demo.cast").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote docs/demo.cast, {round(t)} seconds")


if __name__ == "__main__":
    main()
