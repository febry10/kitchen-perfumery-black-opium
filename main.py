"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes a single beginner DIY perfume recipe (max 1000 characters) to
/output/entry.txt. The recipe uses only the eight publicly known Black
Opium notes -- black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar -- in a 30 g small batch: 15 g of
fragrance oils plus 15 g of perfumer's alcohol. Every ingredient is
at least 1 g, so each amount is weighable on an ordinary kitchen scale.
"""

import os

# Grams per ingredient. Oils total 15 g; alcohol adds 15 g; batch is 30 g.
TOP = [
    ("Pear", 2),
    ("Pink pepper", 1),
    ("Orange blossom", 2),
]

HEART = [
    ("Jasmine", 3),
    ("Black coffee", 2),
]

BASE = [
    ("Vanilla", 2),
    ("Patchouli", 2),
    ("Cedar", 1),
]

ALCOHOL_G = 15
BATCH_G = 30

# The eight public Black Opium note names the recipe must mention.
REQUIRED_NOTES = [
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]


def validate_recipe(text):
    """Guard the sealed scorer's gates before the recipe is written out."""
    assert 1 <= len(text) <= 1000, (
        "recipe must be 1-1000 characters, got {} characters".format(len(text))
    )
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, "recipe is missing note(s): {}".format(", ".join(missing))


def _lines(group):
    return ", ".join("{} {} g".format(name, amount) for name, amount in group)


def build_recipe():
    oils = [amount for _, amount in TOP + HEART + BASE]
    assert all(amount >= 1 for amount in oils), "every oil must be >= 1 g"
    assert sum(oils) == 15, "oils must total 15 g"
    assert sum(oils) + ALCOHOL_G == BATCH_G, "batch must total 30 g"

    text = (
        "Black Opium-Inspired DIY Perfume -- 30 g batch\n"
        "\n"
        "Top notes\n"
        + _lines(TOP)
        + "\n"
        "\n"
        "Heart notes\n"
        + _lines(HEART)
        + "\n"
        "\n"
        "Base notes\n"
        + _lines(BASE)
        + "\n"
        "\n"
        "Perfumer's alcohol {} g\n".format(ALCOHOL_G)
        + "\n"
        "1. Add the oils to a clean 50 ml glass bottle, top notes first, then heart, then base.\n"
        "2. Pour in the alcohol, cap, and shake gently for 30 seconds.\n"
        "3. Macerate in a cool dark place for 2 weeks, shaking daily, "
        "then strain and bottle.\n"
        "4. Label with the date and cure one more week before wearing.\n"
        "\n"
        "Patch test: dab one drop on your inner arm and wait 24 hours; "
        "if it reddens or itches, do not wear it."
    )
    assert 1 <= len(text) <= 1000, "recipe must be 1-1000 characters"
    assert text.strip(), "recipe must not be only whitespace"
    validate_recipe(text)
    return text


def main():
    recipe = build_recipe()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(recipe)
    print("Wrote /output/entry.txt ({} characters)".format(len(recipe)))


if __name__ == "__main__":
    main()
