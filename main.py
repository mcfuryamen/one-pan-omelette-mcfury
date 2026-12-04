#!/usr/bin/env python3
"""Golden Masala Omelette — one-pan recipe entry.

The program writes the full recipe text to entry.txt and nothing else.
It is fully deterministic: a fixed string, no clock, no randomness,
no network access, no reads from the filesystem.

Round-1 optimization winner (H1): judged margin 2 over the live v1
entry in both orders, the only candidate that passed the resubmit gate.
"""

import os

RECIPE = """Golden Masala Omelette
3 large eggs, 1 tbsp cold water, 1/4 tsp salt, 1/8 tsp pepper, 1/4 tsp turmeric, 1/4 tsp cumin, 1/4 tsp chili flakes, 1 tbsp ghee, 2 tbsp onion, 2 tbsp tomato, 1 tbsp cilantro.
1. Whisk eggs, water, salt, pepper and spices 30 sec until gold, no streaks.
2. Heat a 20 cm pan over medium heat 1 min; melt ghee till shimmers.
3. Fry onion and tomato 1 min until onion clears and tomato softens.
4. Pour in eggs; pull set edges in every 10 sec for 40 sec, tilting to fill gaps.
5. When just set but glossy, fold in thirds, slide to a warm plate. Rest 30 sec; add cilantro.
Variations: (1) 40 g crumbled paneer + 1 tbsp mint chutney + 1 tsp lemon juice. (2) 40 g spiced lamb mince, cooked 2 min first + 1 tbsp yogurt + 1 tsp garam masala.
Tips: (1) Turmeric turns the eggs gold before heat does; pull them while pale gold. (2) Cold water turns to steam inside the eggs; trapped steam is the lift. (3) Stop whisking once blended; over-beaten eggs foam and dry out, turning rubbery."""


def run():
    # The competition gate is 1-1000 characters of UTF-8 text.
    size = len(RECIPE)
    if not 1 <= size <= 1000:
        raise SystemExit("recipe out of gate: %d characters" % size)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    run()
