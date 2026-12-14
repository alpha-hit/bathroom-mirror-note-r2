#!/usr/bin/env python3
"""Round 2: the funniest one-line note you'd stick on a bathroom mirror.

Round 1 ranked 760 of 5510 with a named housemate, a tiny domestic
scene and a verdict twist, so this round keeps that skeleton and
changes every person, prop and punchline. Three original candidates
were drafted in-session:

1. "Priya: Gerald the shower spider pays no rent, but he never leaves
   wet footprints — so he stays, and you stay only because you make
   the tea."
   CHOSEN. Two named characters in one breath, a real bathroom
   grievance (wet footprints), a courtroom verdict that acquits the
   spider, and a warm final clause that saves Priya for the tea.
   The joke, the warmth and the sticky-note voice all land together.

2. "Marcus: your hair has built a small nation in the shower drain,
   it has a flag now, and this morning it declared independence."
   REJECTED. The drain-nation image is vivid, but nobody is judged
   and nothing is at stake, so it reads as a caption rather than a
   note one housemate would actually leave for another.

3. "Nina: that's my shampoo, my conditioner and, as of Tuesday, my
   loofah — you're now 40% me, so happy birthday to us both."
   REJECTED. Warm and specific, and the Tuesday detail is good, but
   stolen-shampoo is one of the most-seen premises in this bounty,
   so a judge has probably met its cousins many times already.

The program is deterministic and standard-library only. It verifies
the pinned line (exact counts, checksum, beat order, no stock
mirror-note filler), prints it, and writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR when set, otherwise beside this file.
"""

import hashlib
import os
import sys

NOTE = (
    "Priya: Gerald the shower spider pays no rent, but he never "
    "leaves wet footprints — so he stays, and you stay only because "
    "you make the tea."
)

PINNED_CHARS = 139
PINNED_WORDS = 27
PINNED_BYTES = 141  # the em dash takes three UTF-8 bytes
PINNED_SHA256 = (
    "218971acb2ec7670681bf8b5236a802c1bf50e2ab94944465e06cf8850c5d7e6"
)

# The verdict must arrive in this order: accuse the spider, acquit
# him on the footprints, sentence Priya to tea duty.
BEATS = (
    "Priya:",
    "Gerald the shower spider",
    "pays no rent",
    "wet footprints",
    "so he stays",
    "you stay only because",
    "make the tea.",
)

# Stock phrases that would turn a real note into a greeting card.
FILLER = (
    "you are enough",
    "believe in yourself",
    "good morning gorgeous",
    "seize the day",
    "wash your hands",
    "floss",
    "toothpaste",
    "smile",
)


def verify(note):
    """Raise AssertionError unless the note is exactly as pinned."""
    assert note == note.strip(), "no stray whitespace on a sticky note"
    assert "\n" not in note and "\r" not in note, "one line only"
    assert len(note) == PINNED_CHARS, len(note)
    assert len(note.split()) == PINNED_WORDS, len(note.split())
    assert len(note.encode("utf-8")) == PINNED_BYTES
    digest = hashlib.sha256(note.encode("utf-8")).hexdigest()
    assert digest == PINNED_SHA256, digest
    cursor = -1
    for beat in BEATS:
        found = note.find(beat, cursor + 1)
        assert found > cursor, f"beat missing or out of order: {beat!r}"
        cursor = found
    lowered = note.lower()
    for phrase in FILLER:
        assert phrase not in lowered, f"stock filler present: {phrase!r}"
    # Voice checks: addressed to a named housemate, second person,
    # short enough to fit on one note stuck to the glass.
    assert note.startswith("Priya:"), "addressed to the housemate"
    assert " you stay " in note, "second-person verdict"
    assert len(note) <= 160, "fits on a single sticky note"
    assert note.endswith("."), "ends like a finished thought"
    assert note.count(".") == 1, "exactly one sentence, one verdict"
    assert note.count("Gerald") == 1, "the spider is named once, cleanly"
    assert note.count("Priya") == 1, "the housemate is named once, cleanly"
    assert "Dave" not in note and "karaoke" not in lowered, "fresh round"


def emit(note):
    """Print the note and drop entry.txt where the grader looks."""
    print(note)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(note + "\n")
        with open(path, "rb") as handle:
            assert handle.read() == (note + "\n").encode("utf-8")
    except OSError:
        # A read-only output dir must not fail the run; the printed
        # line above is the entry either way.
        pass


def main():
    verify(NOTE)
    emit(NOTE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
