#!/usr/bin/env python3
"""Write a beginner perfume recipe entry to /output/entry.txt."""

import os

ENTRY = """Santal 33 at the Kitchen Table (inspired-by, not the original)
Beginner sandalwood-led eau de parfum, 100 g batch (~15.5% fragrance).
Weigh on a 0.01 g scale:
- Perfumer's alcohol: 84.5 g
- Sandalwood oil: 6.0 g
- Cedarwood oil: 3.0 g
- Iris accord: 2.0 g
- Cardamom oil: 1.2 g
- Leather accord: 1.0 g
- Papyrus accord: 1.0 g
- Violet leaf absolute: 0.8 g
- Ambrox (ambroxan): 0.5 g
Total: 100.0 g

Method:
1. In a clean glass bottle, stir ambrox into the alcohol until dissolved.
2. Add sandalwood, cedar, leather, papyrus and iris; swirl gently.
3. Add cardamom and violet last; cap, shake 30 seconds.
4. Macerate 4 weeks in a cool, dark cupboard, shaking weekly. Rest 48 hours, then decant to a spray bottle; the woods soften as it cures.

Safety: check each supplier's IFRA/usage limits first. Patch test: spray a little on your inner elbow, wait 24 hours, stop if redness, itching or burning occurs. Keep from eyes, flames and children; never use on broken skin.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass


if __name__ == "__main__":
    main()
