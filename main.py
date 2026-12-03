# Entry for "One Pound, One Perfect Banana Cake"
# (make.fun bounty u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
#
# Writes one complete classic banana cake recipe built on one pound each of
# flour, butter, sugar, eggs and very ripe bananas -- with every amount in
# grams, mixing and baking steps with times and temperatures, two variations
# and three fail-proof tips -- to $MAKEFUN_OUTPUT_DIR/entry.txt, or
# /output/entry.txt when the variable is unset. Python 3.13, standard
# library only, no network.

import os
import sys

ENTRY = """One-Pound Banana Cake

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8 large), very ripe bananas (about 4, black skins).

Heat oven to 180\u00b0C (160\u00b0C fan). Butter and line a 23 cm round tin.
Cream butter and sugar 3 min until pale and fluffy. Beat in eggs one at a time. Mash the bananas; stir in with 1 tsp vanilla. Fold in flour and 2 tsp baking powder until just combined.
Pour in and level the top. Bake 55\u201360 min until deep golden; a skewer in the centre comes out clean and the top springs back.
Cool 10 min in the tin, then turn out. Slice warm: tender golden crumb, buttery edges, banana in every bite.

VARIATIONS: Stir in 100 g dark chocolate chips before baking. Swap half the sugar for brown sugar plus 1 tsp cinnamon for a caramel-spiced loaf.

TIPS: Use black-speckled bananas \u2014 underripe fruit tastes flat. Don't overmix after the flour goes in, or the crumb turns tough. Bake in the centre of the oven; don't open the door before 45 min, so it rises evenly."""

# Usage: python3 main.py [--help]
# Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-pound banana cake recipe to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry text must be 1-1000 characters. Fail loudly
# instead of silently writing an entry that cannot pass.
if not 1 <= len(ENTRY) <= 1000:
    print(f"error: entry must be 1-1000 characters, got {len(ENTRY)}", file=sys.stderr)
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Post-write verification: read the written file back and confirm it is
# exactly the recipe text and still inside the 1-1000 character gate.
# A disk or encoding fault must fail loudly instead of producing a
# broken entry that looks successful.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    print("error: entry.txt content does not match the recipe text", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 1000:
    print(f"error: written entry must be 1-1000 characters, got {len(written)}", file=sys.stderr)
    sys.exit(1)
print(f"verified: wrote {len(written)} characters to {out_path}")
