#!/usr/bin/env python3
"""Banana cake entry: writes one complete one-pound banana cake recipe
to /output/entry.txt (gate: 1-1000 UTF-8 chars). Deterministic, no network."""
import os

RECIPE = """One-Pound Banana Cake — 1 lb (454 g) each: flour, butter, sugar, eggs (about 8), very ripe bananas (about 4). Butter and flour a 9-inch round pan; heat oven to 175°C (350°F).

Cream butter and sugar 4 minutes until pale and fluffy. Beat in eggs one at a time, then mash in bananas with 1 tsp vanilla. Fold in flour with 1 tsp baking powder and 1/2 tsp salt until just combined.

Bake 50-55 minutes until deep golden; a skewer comes out with moist crumbs, not wet batter. Cool 15 minutes in the pan, then turn out. The crumb is tender and buttery, the top caramelised, every bite full of ripe banana and brown sugar.

Variations: fold in 100 g dark chocolate chunks and a pinch of cinnamon; or bake as muffins, 20-22 minutes, with a brown-sugar crumble top.

Tips: 1. Use bananas black all over — underripe fruit makes a dry, bland cake. 2. Stop mixing the moment the flour disappears, or the crumb turns tough. 3. Don't open the oven door before 40 minutes, so the rise sets evenly."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
