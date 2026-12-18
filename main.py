"""Kitchen Perfumery entry: a beginner DIY perfume recipe inspired by the
publicly known notes of Black Opium. Writes the recipe text to
/output/entry.txt (at most 1000 characters)."""

import os

RECIPE = """Midnight Coffee Vanilla: beginner DIY perfume inspired by Black Opium's public notes, 30 g at 15% strength.

Weigh on a 0.1 g scale into a glass bottle: perfumer's alcohol (96% ethanol) 25.5 g; vanilla absolute 1.2 g; coffee absolute 0.9 g; jasmine absolute 0.6 g; orange blossom absolute 0.5 g; pear fragrance oil 0.4 g; patchouli essential oil 0.4 g; cedarwood essential oil 0.3 g; pink pepper essential oil 0.2 g.

Steps: 1) Add the eight fragrance materials and swirl: vanilla and coffee lead, jasmine and orange blossom are the white-flower heart, pear and pink pepper sparkle on top, patchouli and cedar ground it. 2) Add alcohol, cap, shake 1 minute, label with date. 3) Macerate 2 weeks in a cool dark cupboard, shaking gently daily week one, then cure 1 more week undisturbed. Filter through coffee paper if cloudy.

Safety: flammable; keep from flames. Patch test: spray inner elbow once, wait 24 hours, wear only if no redness/itching. Avoid broken skin/eyes; stop if irritation occurs."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
