import os

ENTRY = """1. Boil a kettle; meanwhile dice 2 potatoes small, slice 2 carrots (minutes 0-5).
2. Split soup between two pots; add hot unsalted water to double each, 1.5 litres for a 3-litre pot (minute 5).
3. Add potato, carrot, 200g frozen peas, 1 tablespoon tomato paste, 1 teaspoon each garlic powder and dried herbs, plus pepper. Simmer 12 minutes, until potato is tender.
4. Taste at minute 17; stir in 2 teaspoons lemon juice or vinegar. Still harsh? Add 250ml water, simmer 2 minutes.
5. Serve one pot, yogurt swirled into bowls if you like; cool and freeze the other for later.
Why: doubling unsalted volume halves salt per spoonful, while vegetables and acid restore flavour.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
