#!/usr/bin/env python3
"""Write the Santal 33 beginner recipe entry (100 g, 18% parfum).

Stdlib only. Writes UTF-8 text to /output/entry.txt, falling back
to ./output/entry.txt when /output cannot be created or written.
Exits 1 if the entry is outside the 1-1000 character gate.
"""

import os
import sys

ENTRY = """Santal 33 at the Kitchen Table (100 g)
Beginner recipe inspired by Santal 33: sandalwood, cardamom,
iris, violet, ambrox, leather, papyrus, cedar. Need a 0.1 g
scale, beaker, amber spray bottle; weigh, don't count drops:
Perfumer's alcohol 82.0 g; sandalwood oil 5.0 g; cedarwood oil
2.5 g; ambroxan (10% in DPG) 3.0 g; iris/orris butter (10%
dilution) 2.0 g; violet leaf absolute (10% dilution) 1.0 g;
cardamom oil 1.0 g; leather fragrance accord 2.0 g; papyrus oil
1.5 g. Total: 100.0 g (18% parfum).
1. Weigh oils, accord and ambroxan into the beaker, heaviest
first; stir 1 minute.
2. Add alcohol slowly, stirring; funnel into the bottle,
label and date it.
3. Macerate 4 weeks in a cool, dark cupboard, shaking every
2-3 days; cure 1 more week undisturbed. It settles into creamy
sandalwood, powdery iris, soft leather.
Warning: patch-test first: dab one drop inside your elbow, wait
24 hours; do not use if it itches or reddens. Keep off broken
skin, away from eyes and flames.
"""


# Brief gate: entry must be 1-1000 chars; fail before writing if outside.
MIN_CHARS = 1
MAX_CHARS = 1000


def write_entry():
    """Write ENTRY, preferring /output and falling back to ./output."""
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            return path
        except OSError:
            continue
    return None


def main():
    count = len(ENTRY)
    if not MIN_CHARS <= count <= MAX_CHARS:
        print(
            f"error: entry is {count} chars, gate is {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    path = write_entry()
    if path is None:
        print("error: could not write entry.txt", file=sys.stderr)
        return 1
    print(f"OK: {path} written, {count} chars (gate {MIN_CHARS}-{MAX_CHARS})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
