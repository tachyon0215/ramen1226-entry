#!/usr/bin/env python3
"""Write the one-line ramen recipe to /output/entry.txt.

The trick is a mechanism, not a garnish: a yolk whisked with soy tare
and tempered by slowly adding the hot ginger chicken stock emulsifies
into tonkotsu-style cream without pork or hours of boiling. 193
characters, one sentence, inside the 200-character gate; quantities,
noodle timing and toppings all named. Selection record in SELECTION.md
(7 candidates scored, this line 41/45).
"""

import os

RECIPE = (
    "Simmer 500ml chicken stock with ginger 10 min, whisk a yolk and "
    "2 tbsp soy in bowl, slowly add hot stock for tonkotsu cream "
    "without pork, add 120g noodles boiled 90s, scallions and chili crisp."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
