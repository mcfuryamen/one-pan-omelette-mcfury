import os

ENTRY = """Cacio e Pepe Omelette
3 large eggs, 2 tbsp starchy pasta water, 1/4 tsp salt, 1 tsp cracked black pepper, 1 tbsp butter, 40 g pecorino, 1 tbsp parsley.
1. Whisk eggs, pasta water, salt and half the pepper 30 sec until pale and frothy.
2. Melt butter in a 20 cm pan over medium heat 1 min; toast the rest of the pepper 20 sec until it smells sharp.
3. Pour in eggs over medium-low heat; draw set edges in every 10 sec for 40 sec.
4. When just set but glossy, scatter pecorino, fold in thirds, slide to a warm plate. Rest 30 sec; add parsley.
Variations: (1) 40 g crisp pancetta + 30 g pecorino + 1/2 tsp black pepper. (2) 30 g pecorino + 1 tbsp toasted breadcrumbs + 1 tsp lemon zest.
Tips: (1) Starchy pasta water coats the curd, so steam stays trapped and eggs turn creamy, never rubbery. (2) Toast pepper in butter first; raw pepper stays harsh, bloomed pepper turns warm and fragrant. (3) Pecorino goes on off the heat; cheese in a hot pan clumps, while carryover melts it into golden cream."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
