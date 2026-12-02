"""Write the One-Pound Banana Cake recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

The recipe text is fixed at import time, so every run produces exactly the
same bytes (deterministic, standard library only).
"""

import os

TEXT = """One-Pound Banana Cake
Ingredients: 1 lb (454 g) each of flour, soft butter, sugar, eggs (about 8 large), and very ripe bananas, mashed.
Heat oven to 350F (175C). Grease and line a 10-inch tube pan.
1. Cream butter and sugar 4 min until pale and fluffy.
2. Beat in eggs one at a time, then bananas.
3. Fold in flour gently just until no dry streaks remain.
4. Fill pan, level top. Bake 60-70 min until deep golden and a skewer comes out clean; top springs back when pressed.
5. Rest 15 min, turn out, slice warm: tender golden crumb, buttery aroma, sweet banana in every bite.
Variations: 1) Walnut crunch: fold in 1 cup chopped toasted walnuts. 2) Chocolate marble: swirl in 1/2 cup melted dark chocolate.
Tips: 1) Moist: stop at a clean skewer while crumbs still look damp, so it finishes without drying. 2) Even rise: use room-temperature eggs and level the batter, so it lifts straight. 3) Banana flavour: use black-spotted bananas, mashed by hand to leave sweet pockets."""


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return path


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
