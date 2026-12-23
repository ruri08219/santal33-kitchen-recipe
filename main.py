#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table — make.fun entry.

Writes one beginner DIY perfume recipe (at most 1000 characters)
to /output/entry.txt. Standard library only.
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


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 1000 or not text.strip():
        print(f"entry text out of gate: {len(text)} characters", file=sys.stderr)
        return 1

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {dest} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
