#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes a gram-precise recipe to /output/entry.txt, the file the
make.fun gate checks (UTF-8 text, aiming for at most 900 characters).

Everything is weighed, because "one spoon of matcha" is how you get
a pale, bitter glass. The ratios: 4g matcha to 60g water keeps it
vivid, 150g milk keeps it a latte instead of a milkshake, and the
water stays at 75C so the matcha never turns swampy.
"""

import os
import sys

MESSAGE = """ICED MATCHA LATTE (350ml glass, all grams)

YOU NEED: 4g ceremonial matcha, 60g water at 75C, 150g cold whole milk (or oat), 10g honey or 8g sugar, 120g ice, pinch of salt.

1. SIFT the 4g matcha into a bowl — no sifting, no foam, just clumps.
2. WHISK: add 60g water at 75C (never boiling; hotter = bitter). Whisk in fast M-shapes 20 seconds until glossy with fine foam.
3. SWEETEN the milk, not the matcha: stir 10g honey + pinch of salt into 150g cold milk.
4. LAYER: ice in glass, pour milk over, then pour matcha slowly over the back of a spoon so it floats in a green layer.
5. Stir once before drinking.

SECRET: 1:15 matcha-to-water, milk at 4C. Cold milk + warm matcha = clean layers; warm milk dilutes. No thermometer? Boiling water rested 2 min = ~75C.

VARIANTS: less sweet 5g honey; oat milk, same 150g; stronger 5g matcha + 75g water."""


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = MESSAGE.strip()
    assert text, "entry must not be empty"
    assert len(text) + 1 <= 900, f"entry is {len(text)} chars, gate allows 900"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
