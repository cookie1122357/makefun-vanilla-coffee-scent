"""Luxury Vanilla Coffee Room Scent Recipe entry (v1 draft)."""

import os

TEXT = (
    "Simmer 30 g coffee beans, 15 ml vanilla extract and 2 cinnamon "
    "sticks in 500 ml water on the lowest heat, topping up so it never "
    "boils dry. Warm coffee-shop scent; room only, not for skin."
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
