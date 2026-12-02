#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas) to <OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os
import stat

RECIPE = (
    "ONE POUND BANANA CAKE\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs "
    "(8, beaten), very ripe bananas (4-5), mashed; plus 2 tsp "
    "baking powder, 1 tsp vanilla, pinch of salt.\n"
    "Oven 170 C (325 F, gas 3); grease and line a 23 cm (9 in) "
    "round tin. Cream butter and sugar 4-5 min until pale and fluffy. "
    "Beat in eggs, then vanilla and bananas. Sift in flour, "
    "baking powder, salt; fold gently till just combined. Spoon "
    "in, smooth top. Bake 60-70 min till deep golden; "
    "a skewer comes out clean, top springs back. Cool 15 min in tin, "
    "turn out - golden, buttery, banana-scented.\n"
    "Variations: (1) Chocolate swirl - marble 100 g melted dark chocolate "
    "through half. (2) Walnut crumble - top with 80 g walnuts, "
    "2 tbsp demerara sugar.\n"
    "Tips: (1) Moist crumb: use nearly black bananas - their sugars keep "
    "it damp. (2) Even rise: weigh all, bake "
    "centre-oven, never open the door early or the middle sinks. "
    "(3) Banana flavour: mash to a pulp, pinch of salt - "
    "it lifts the aroma."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print("Wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
