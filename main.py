#!/usr/bin/env python3
"""Write one complete perfect omelette recipe to /output/entry.txt."""

import os

ENTRY = """Brown-Butter Mushroom & Gruyere Omelette

Whisk 2 eggs + 1 yolk, 1 tbsp creme fraiche, salt and pepper, 20 seconds - just blended, not frothy.

Melt 1 tbsp butter in an 8-inch nonstick pan over medium heat, 1 minute, until foamy. Add 60g sliced shiitake and salt; fry 2 minutes until golden, then push aside.

Pour in the eggs. Medium-low heat, 30 seconds, then stir gently, pulling set edges to the centre, for 1 minute. While the top is still glossy, scatter 30g grated Gruyere and 1 tbsp chives over one half. Fold, slide onto a warm plate, rest 30 seconds.

Variations: (1) Smoked salmon & dill - swap mushrooms and Gruyere for 40g smoked salmon, 1 tbsp dill, a squeeze of lemon. (2) Chorizo & manchego - fry 30g diced chorizo first, use 30g manchego, a pinch of smoked paprika.

Tips: (1) Keep it medium-low: high heat turns eggs rubbery. (2) Take the pan off the heat while the centre still shines; carryover heat finishes it. (3) Warm the plate so the omelette stays golden, never sweaty."""

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
