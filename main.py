"""Golden Butter-Miso Fried Rice -- seriously upgraded fried rice recipe.

Writes one complete fried rice recipe to /output/entry.txt for the
make.fun bounty "The Seriously Upgraded Fried Rice Recipe".

The recipe turns a plain bowl of cold day-old jasmine rice into a
butter-miso fried rice: exact sauce amounts, protein, vegetables,
egg and aromatics, step-by-step cooking with times and heat levels,
two variation ideas, and three tips for grains that stay separate,
smoky and never soggy. The sealed gate requires 1-1000 characters
of UTF-8 text, so the text is validated before it is written.
"""

import os

RECIPE = (
    "GOLDEN BUTTER-MISO FRIED RICE: 2 cups (400g) cold day-old rice.\n"
    "SAUCE: 2 tbsp soy (1 light, 1 dark), 1 tbsp oyster sauce, 1 tsp "
    "sesame oil, pinch sugar.\n"
    "PROTEIN: 150g diced chicken thigh, marinade 10 min: 1 tsp soy, "
    "1/2 tsp cornstarch.\n"
    "VEG & EGG: 2 eggs, 80g peas, 1 carrot, 2 spring onions.\n"
    "AROMATICS: 4 sliced garlic, 1 tbsp ginger, 1 sliced chilli, "
    "2 tbsp butter, 1 tbsp miso.\n"
    "1. Wok highest 1 min; add 1 tbsp oil, fry chicken 2 min, remove.\n"
    "2. Melt butter; fry aromatics 30 sec till fragrant.\n"
    "3. Scramble eggs 30 sec into ribbons.\n"
    "4. Add rice; press flat, leave 1 min to char, toss, repeat once.\n"
    "5. Sauce round wok edge, toss 1 min; stir in miso, peas, carrot, "
    "chicken; toss 1 min.\n"
    "6. Off heat, add spring onions; top with chilli oil.\n"
    "VARIATIONS: (1) Prawns + lime instead of chicken. "
    "(2) Add 100g kimchi.\n"
    "TIPS: (1) Day-old rice only -- fresh rice steams and clumps. "
    "(2) Hottest wok, uncrowded = smoky wok hei. "
    "(3) Sauce round the edge, not on rice -- grains stay separate, "
    "never soggy."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000

# Every required part of a complete fried rice recipe, per the kit:
# exact sauce, protein, vegetables, egg and aromatics, plus the two
# variation ideas and the three grain tips. The program refuses to
# finish if any of these sections is missing from the text.
REQUIRED_MARKERS = (
    "SAUCE:",
    "PROTEIN:",
    "VEG & EGG:",
    "AROMATICS:",
    "VARIATIONS:",
    "TIPS:",
)


def validate(text: str) -> str:
    """Return the recipe text, raising if it cannot pass the gate.

    The sealed gate requires UTF-8 text of 1-1000 characters that is
    not only white space; this also requires every section a complete
    fried rice recipe needs, so a truncated edit fails loudly here
    instead of silently shipping an incomplete entry.
    """
    text = text.strip()
    if not text:
        raise ValueError("recipe text is empty")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"recipe is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"recipe is missing sections: {', '.join(missing)}")
    return text


def main() -> None:
    """Validate the recipe text and write it to /output/entry.txt."""
    text = validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back and confirm what was written is exactly the
    # validated recipe, byte for byte, in valid UTF-8.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry.txt does not match the recipe")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
