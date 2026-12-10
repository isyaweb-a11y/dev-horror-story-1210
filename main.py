#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes one sentence to /output/entry.txt (1-200 chars, UTF-8): a horror
story for developers, 200 characters or fewer, in a single sentence.
Stdlib only.

The nightmare: rm -rf on the wrong server on a Friday evening, and the
only backup is a folder called final_FINAL_v2 that no one has opened in
two years. One sentence, dread that lands at the end — the scare is not
the command, it is the backup that was never a backup.
"""

import os

ENTRY = (
    "At 6pm Friday I typed rm -rf on what I thought was the staging "
    "server, the terminal went quiet, and I remembered the only backup "
    "was a folder called final_FINAL_v2 no one had opened in two years."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1, "entry must be a single sentence"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
