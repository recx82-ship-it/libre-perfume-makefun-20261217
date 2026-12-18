"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short DIY perfume recipe (at most 800 characters),
inspired by Libre's public notes, to /output/entry.txt, falling
back to ./entry.txt when /output is not writable (e.g. a local run).
Every ingredient is in grams for one small 30.00g bottle.
"""

import os
from pathlib import Path

# Revision: grouped the flat ingredient list into top/heart/base
# (lavender named as carrying into the heart), stated the 30.00g
# total the grams sum to, and made mixing order and maceration
# steps explicit for a first-time maker.
ENTRY = """Libre-inspired kitchen perfume, one 30.00g bottle (original blend)
Top: lavender oil 1.20g, mandarin oil 0.60g, blackcurrant bud accord 0.15g, petitgrain oil 0.30g.
Heart: orange blossom absolute 0.75g, jasmine absolute 0.45g (lavender carries through).
Base: musk accord 0.60g, vanilla extract 0.30g, cedarwood oil 0.30g, ambergris accord 0.15g.
Plus perfumer's alcohol 25.20g. Total 30.00g.
Mix: add base, then heart, then top oils to the alcohol in a clean glass bottle; swirl 1 minute, cap, label with the date.
Macerate: rest in a dark cupboard 14 days, swirling daily for the first week; then spray-test on paper and rest 2 more days if harsh.
Patch test: dab a drop on the inner elbow, wait 24 hours, and do not use if it itches or reddens."""
MAX_CHARS = 800
REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar",
    "ambergris", "patch test",
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"entry is missing the {note!r} note")


def main() -> None:
    validate(ENTRY)
    destination = Path(os.environ.get("OUTPUT_FILE", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        destination = Path("./entry.txt")
        destination.write_text(ENTRY, encoding="utf-8")
    print(f"({len(ENTRY)} chars) -> {destination}\n{ENTRY}")


if __name__ == "__main__":
    main()
