"""Midnight Peanut Noodles: a pantry rescue recipe card.

One bowl, no chopping, no extra pan: peanut butter loosened with hot
starchy noodle water into a glossy sauce. Stdlib only, no network.
"""

import os

CARD = """Midnight Peanut Noodles (1 bowl, 8 minutes)
You need: 100g spaghetti or instant noodles, 60g frozen peas, 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp vinegar, 1 tsp sugar, 1/2 tsp chili flakes, 1 tsp sesame oil or seeds.
1. Boil the noodles in salted water until just tender; add the peas for the final 1 minute.
2. Meanwhile whisk the peanut butter, soy, vinegar, sugar, chili and sesame in your eating bowl with 3 tbsp hot noodle water until pourable like double cream.
3. Lift noodles and peas straight into the bowl (a little clinging water is good). Toss 30 seconds off the heat until every strand turns glossy; loosen with noodle water 1 tbsp at a time if it clumps.
Pro tip: never cook the sauce. Hot starchy water melts peanut butter silky, while boiling splits it greasy and dull."""


def main() -> None:
    assert 600 <= len(CARD) <= 1000, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
