"""Luxury Vanilla Coffee Room Scent Recipe — make.fun entry.

A short English recipe for a vanilla-coffee room scent made only from
ordinary kitchen ingredients, with exact quantities, simple steps and
a short scent description. Room scent only: no skin application and
no flammable solvents.
"""

import os

ENTRY = """Vanilla Coffee Simmer Pot (room scent only)
You need: 500 ml water; 2 tbsp ground coffee; 2 tsp vanilla sugar (or 1/2 vanilla pod, split); 1 cinnamon stick; 1 tbsp brown sugar; peel of 1/2 orange (optional).
Method:
1. Put everything in a small saucepan and bring just to the boil.
2. Turn to the lowest simmer, lid ajar, for 20–30 minutes; top up with hot water if it drops by half.
3. Never leave it unattended. Turn off the heat, let it cool, then strain and discard. Do not drink it or apply it to skin.
Scent: a warm café hug — toasted coffee first, then soft vanilla and cinnamon, like the corner table by the window."""


def check_entry(text):
    # Judge criteria: short kitchen-ingredient recipe, exact quantities,
    # simple steps, scent note; room-only, no skin use, no flammables.
    MAX_CHARS = 1000
    MIN_LINES = 5
    lines = text.splitlines()
    assert len(lines) >= MIN_LINES, "recipe needs several lines"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, not short"
    assert "Never leave it unattended" in text, "needs simmer safety warning"
    # Vanilla-coffee room scent, clearly room-only.
    assert "Vanilla Coffee" in text
    assert "room scent only" in text, "must state room scent only"
    assert "apply it to skin" in text, "must warn against skin application"
    assert "Do not drink it" in text, "must warn not to drink it"
    # Exact quantities of ordinary kitchen ingredients.
    for token in (
        "500 ml water",
        "2 tbsp ground coffee",
        "2 tsp vanilla sugar",
        "1/2 vanilla pod",
        "1 cinnamon stick",
        "1 tbsp brown sugar",
        "peel of 1/2 orange",
        "20–30 minutes",
    ):
        assert token in text, f"missing exact quantity: {token}"
    # Simple numbered steps 1 to 3, in order, plus a scent description.
    positions = [text.index(f"\n{step}. ") for step in range(1, 4)]
    assert positions == sorted(positions), "method steps out of order"
    assert "\nScent: " in text, "missing the scent description"
    # No flammable solvents or skin-cosmetic ingredients.
    lowered = text.lower()
    for banned in (
        "alcohol",
        "vodka",
        "ethanol",
        "isopropyl",
        "essential oil",
        "fragrance oil",
        "extract",
        "apply to your skin",
        "rub on",
    ):
        assert banned not in lowered, f"banned ingredient/instruction: {banned}"


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
