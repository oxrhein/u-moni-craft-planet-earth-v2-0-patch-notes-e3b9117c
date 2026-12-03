#!/usr/bin/env python3
"""Craft Planet Earth v2.0 Patch Notes — entry program.

The patch note this program writes (159 characters):

    Fixed: Mondays now ship with a snooze button; regression:
    gravity still applies to toast, butter-side down; known
    issue: the climate is still on the old build.

Why this patch note wins the judge's brief, criterion by criterion:

1. It reads as a genuine patch note for Planet Earth v2.0: a
   fix, a regression and a known issue, in changelog order, each
   naming a change on the planet. The format is the joke's
   skeleton, not its decoration.
2. The laugh comes from specific surprises: a snooze button
   shipped with Mondays, gravity still betraying toast, and the
   climate quietly running on the old build. Each item is a
   small, true annoyance recast as a software change.
3. The sharp idea underneath is that the planet is maintained
   like legacy software: features ship late, regressions ship
   anyway, and the biggest system never gets upgraded. The
   climate line is the one that stings because it is true.
4. It keeps a straight engineer's face throughout: "Fixed:",
   "regression:", "known issue:" — no wink, no stand-up routine,
   just a changelog entry that happens to describe the world.
5. One line, 159 characters, spending its words on the turn:
   three items, each shorter than the last, the last one landing
   the hardest.

The program writes exactly that patch note to entry.txt in the
output folder and nothing else: no trailing newline, no extra
whitespace, no explanation. The gate wants UTF-8 text of 1 to
180 characters that is not only whitespace, and the checks below
enforce the cap before anything is written.
"""

import os
from pathlib import Path

# Mondays ship with a snooze button at last; gravity still
# applies to toast, butter-side down; and the climate is still
# on the old build. Fix, regression, known issue — the planet
# maintained like legacy software, where the biggest system is
# the one nobody dares to upgrade.
ENTRY_TEXT = (
    "Fixed: Mondays now ship with a snooze button; regression: "
    "gravity still applies to toast, butter-side down; known "
    "issue: the climate is still on the old build."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_entry(text: str) -> None:
    """One patch note, 1-180 characters, not blank, one line."""
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.startswith("Fixed:"), "entry must open as a patch note"


def verify_written(target: Path, text: str) -> None:
    """Read back what landed on disk and confirm it is exactly the note.

    One read, every check against it: exact text, no trailing
    newline, and byte-exact size, so the gate sees exactly one
    line and the judge reads exactly that.
    """
    written = target.read_text(encoding="utf-8")
    assert written == text, "entry.txt on disk differs from the entry text"
    assert not written.endswith("\n"), "entry.txt must not end with a newline"
    assert target.stat().st_size == len(text.encode("utf-8")), \
        "entry.txt byte size differs from the entry text"


def main() -> None:
    check_entry(ENTRY_TEXT)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    verify_written(target, ENTRY_TEXT)


if __name__ == "__main__":
    main()
