"""Fridge Raid Breakfast entry: writes the winning recipe to /output/entry.txt.

Python 3.13, standard library only. The entry is one complete recipe:
a catchy name, exact amounts, numbered steps in order, and a protein
figure per serving with the maths shown. Gate: 1-1000 characters UTF-8.
"""

import os

ENTRY = """THE 7:40 WARUNG-EGG PAN
The breakfast I make at 7:40, ten minutes before my 8 o'clock class, from the Rp5.000 eggs at the warung downstairs and whatever my kos fridge holds.

YOU NEED (1 serving)
- 2 eggs (~12 g protein)
- 40 g rolled oats (~5 g)
- 30 g cheddar, grated (~7 g)
- 60 g frozen mixed veg
- 1 tsp oil, salt, chilli flakes

1. Heat the oil in one pan over medium heat. Fry the frozen veg - peas, carrots, corn - for 2 minutes, until the ice is gone.
2. Beat the eggs with the oats, a pinch of salt and the chilli. Pour over the veg.
3. Scatter the cheese on top. Lid on - or a plate over the pan - and cook 3 minutes, until the bottom is crisp and golden and the oats have gone crunchy at the edges.
4. Slide it onto a plate, fold it in half like an omelette, and eat it standing up if you must.

Protein: ~24 g per serving (eggs 12 + oats 5 + cheese 7). One pan, one hob, ten minutes, about Rp8.000."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
