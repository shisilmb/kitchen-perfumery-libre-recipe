"""Write an original inspired-by Libre DIY perfume recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """Libre-Inspired Kitchen Perfume (one 15 ml bottle, 10.00 g)
Original inspired-by blend, not the proprietary formula. Use cosmetic
fragrance/essential oils and a 0.01 g scale.

Top: lavender 0.40 g, mandarin 0.20 g, blackcurrant 0.10 g, petitgrain 0.10 g
Heart: orange blossom 0.25 g, jasmine 0.20 g (lavender blooms here too)
Base: musk 0.25 g, vanilla 0.20 g, cedar 0.15 g, ambergris accord 0.15 g
Perfumer's alcohol (96%): 8.00 g

Mix base, heart, then top oils in the bottle. Add alcohol, cap, swirl
30 seconds. Macerate cool and dark 14 days, shaking gently daily in
week one. Rest a day, then try on a paper strip.

Patch test: dab a drop inside the elbow, wait 24 hours, and do not use
if it itches or reddens. Keep from eyes and broken skin.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
