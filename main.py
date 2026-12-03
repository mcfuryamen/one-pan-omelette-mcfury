"""One Pan, One Perfect Omelette - entry program.

Writes the complete omelette recipe as plain text to entry.txt.
Deterministic: no clock, no randomness, no network, no file reads.
"""

import os

RECIPE = """Brown-Butter Crackling Parmesan-Crust Omelette
3 large eggs, 1 tbsp cold water, 1/4 tsp fine salt, 1/8 tsp white pepper, 2 tbsp unsalted butter, 3 tbsp grated Parmesan, 40 g grated Gruyere, 1 tbsp chives, 1 tsp creme fraiche.
1. Whisk eggs, water, salt and pepper 30 sec until uniform, no streaks.
2. Heat a 20 cm non-stick pan over medium heat; melt butter 1 min until amber, brown-flecked.
3. Sprinkle Parmesan; let it crisp 30 sec into a lacy, crackling golden crust.
4. Pour in eggs; stir constantly 20 sec, scraping the base.
5. When just set but glossy, scatter Gruyere and chives, fold in thirds, slide onto a plate. Rest 30 sec; top with creme fraiche.
Variations: (1) Smoked Gouda + diced ham + Dijon. (2) 40 g caramelised apple + 30 g sharp cheddar + sage.
Tips: (1) Cold water steams inside the eggs; that is the fluff. (2) Rest it uncovered so the crust stays crisp; carryover heat finishes the eggs. (3) Never use high heat; brown butter burns in seconds and the eggs go rubbery."""

def main():
    # Gate guard: the entry must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(RECIPE) <= 1000, "entry out of gate: %d chars" % len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
