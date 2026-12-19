"""Kitchen perfumery entry.

An original inspired-by recipe in grams for one small bottle:
lavender-citrus top, orange-blossom heart, musk-vanilla base,
with maceration steps and a patch-test safety note.
"""

import os

TEXT = """Inspired-by Libre Kitchen Perfume (30 g bottle, original blend)
Base: 24 g perfumer's alcohol or high-proof vodka, 3 g distilled water.
Top: 0.45 g lavender oil, 0.30 g mandarin oil, 0.15 g blackcurrant bud absolute, 0.20 g petitgrain oil.
Heart: 0.35 g lavender oil, 0.30 g orange blossom absolute, 0.25 g jasmine absolute.
Base notes: 0.40 g white musk fragrance oil, 0.30 g vanilla absolute, 0.20 g cedarwood oil, 0.10 g ambergris-style accord.
Method: add base notes to alcohol, then heart, then top; swirl, rest 24h, add water, bottle dark and macerate 14 days, shaking daily.
Safety: patch-test on the inner elbow for 24h; stop if irritated, keep off broken skin and away from flame."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
