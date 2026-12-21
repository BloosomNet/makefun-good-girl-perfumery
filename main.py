"""Write the Good Girl inspired-by kitchen perfume recipe to entry.txt.

The scent oils sum to 6.00 g in a 30.00 g batch, a 20 percent load:
florals carry the heart while the gourmand base stays underneath.
"""

import os

RECIPE = """Good Girl, Inspired — Kitchen Perfume, 30.00 g (inspired-by only, not the original)
You need cosmetic-grade fragrance oils/absolutes, 0.01 g scale, gloves, amber glass spray bottle.
Formula (20% scent): perfumer's alcohol 24.00 g. Top: almond 0.90 g, coffee 0.75 g. Heart: tuberose 1.35 g, jasmine sambac 1.20 g. Base: tonka bean 0.75 g, cacao 0.45 g, vanilla 0.60 g. Scent 6.00 g; total 30.00 g. Florals lead; coffee-cacao warms; almond-tonka-vanilla sweetens.
1. Tare bottle on scale. Weigh base first (tonka, cacao, vanilla), swirl; add heart (tuberose, jasmine sambac), then top (almond, coffee). Cap, rest concentrate 24 h.
2. Pour in alcohol slowly, cap, shake gently 30 seconds until clear.
3. Macerate/cure cool/dark 14 days, shake daily week 1; best 3-4 weeks. Label it.
Safety: flammable, away from flame; never ingest. Patch-test 1 spray inside elbow, wait 24-48 h; stop if red/itchy/burning. Avoid eyes/broken skin; obey supplier skin-safe/IFRA limits; check almond/floral allergy."""

def write_entry():
    """Save the recipe where the harness expects it, then echo it."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    write_entry()
