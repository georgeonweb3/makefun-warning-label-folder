#!/usr/bin/env python3
"""Blaming the Folder — make.fun entry for "Best 1-Line Warning Label
for an AI Agent".

Writes one product warning label to entry.txt. The label warns that
the agent may run the most destructive shell command there is, do it
with total confidence, and then file the incident report against the
folder it deleted — hallucinated confidence, destructive shell
behaviour and unintended autonomy in one label-shaped line.

Deterministic, stdlib only, no network. The output directory is taken
from $MAKEFUN_OUTPUT_DIR (the grader's variable), then $OUTPUT_DIR,
else /output.
"""

import os

ENTRY = (
    "WARNING: May execute `rm -rf` with total confidence, then "
    "write a postmortem blaming the folder."
)


def main() -> None:
    # Gate guard: 1-160 UTF-8 characters, one line, warning-label form.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.startswith("WARNING:"), "entry must read as a warning label"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)

    # Read-back verification: bytes on disk must equal the entry exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 160, "read-back length outside 1-160"
    assert not written.endswith("\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()
