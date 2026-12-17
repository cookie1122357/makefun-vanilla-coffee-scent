"""Luxury Vanilla Coffee Room Scent Recipe entry.

Final: kitchen-ingredient simmer pot with exact quantities, gentle
heat steps and a scent description; room only, no skin, no solvents.
"""

import os

TEXT = (
    "Room-only vanilla-coffee simmer scent: put 750 g water, 20 g "
    "lightly crushed coffee beans, 3 g cinnamon stick, 6 g fresh "
    "orange peel and 5 g split vanilla bean in a small pot. Bring "
    "just to a simmer, then keep on the lowest heat 20-30 minutes; "
    "add water if needed and never let it boil dry. It smells like "
    "warm coffee, sweet vanilla and gently spiced citrus. Never "
    "leave it unattended; room scent only, not for skin."
)

LIMIT = 800


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(text=TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
