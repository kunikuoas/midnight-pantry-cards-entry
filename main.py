"""Midnight Pantry Rescue Recipe Cards entry.

Writes one structured recipe card (600-950 characters) to
/output/entry.txt, falling back to ./entry.txt locally.
"""

import os

TEXT = """Midnight Garlic-Chili Pantry Noodles (serves 1, 10 minutes)
Ingredients: 90g spaghetti or instant noodles; 2 tbsp neutral oil; 2 garlic cloves, sliced; 1 tsp chili flakes; 1 tbsp soy sauce; 1 tsp sugar; 1 tsp vinegar; 2 tbsp pasta water; 1 egg (optional); spring onion or frozen peas if you have them.
Method: 1) Boil noodles in salted water until just tender; save a mug of the water. 2) Meanwhile warm oil on low, fry garlic and chili 60 seconds until pale gold, not brown. 3) Off heat, stir in soy, sugar, vinegar and 2 tbsp pasta water. 4) Toss noodles through the sauce 30 seconds until glossy; add peas or a fried egg on top.
Pro tip: a spoon of peanut butter whisked into the sauce turns it creamy and keeps you full till morning."""


def main() -> None:
    # Gate: 1-1000 characters; the brief asks for a 600-950 card.
    assert 600 <= len(TEXT) <= 950, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
