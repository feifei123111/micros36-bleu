"""Kitchen perfumery, inspired by Bleu de Chanel (gate: 800 chars).

Only the public notes are used: lemon, grapefruit, mint, ginger,
cedarwood, sandalwood and incense. The blend is built as a small
pyramid a kitchen scale can actually weigh -- nothing under
0.4 g, everything in 0.2 g steps a home perfumer can hit:

- top: lemon and mint for the first bright minute;
- heart: grapefruit and ginger, the sparkling middle;
- base: cedarwood, sandalwood and incense to anchor it for hours.

The oils total exactly 10.0 g, cut into 40 g of perfumer's
alcohol for a roughly 20 percent eau de parfum strength. Base
oils go in first, then heart, then top, so the volatile citrus
spends the least time exposed. Two weeks of maceration in the
dark lets the incense and woods marry; a further week of rest
after any adjustment keeps the edges from shouting. The safety
line is a real patch test, not decoration: citrus oils can
irritate, so the finished blend is dabbed diluted on the inner
elbow and watched for a day before it goes anywhere else.
"""

import os
import sys

RECIPE = (
    "Inspired-by Bleu, kitchen batch (50 g). "
    "Weigh into a dark glass bottle: sandalwood 2.6 g, cedarwood "
    "2.2 g, incense 1.8 g, lemon 1.2 g, grapefruit 1.0 g, ginger "
    "0.8 g, mint 0.4 g (10.0 g oils). "
    "Add base oils first, then ginger and grapefruit, then lemon "
    "and mint; swirl 1 minute. "
    "Pour in 40 g perfumer's alcohol, cap, and shake 30 seconds. "
    "Macerate 14 days in a cool dark cupboard, shaking gently "
    "once a day; rest 3 more days, then bottle. "
    "Patch test first: dab one diluted drop inside your elbow "
    "and wait 24 hours; skip use if it itches or reddens."
)


def emit():
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")
    except OSError:
        sys.stdout.write(RECIPE + "\n")


if __name__ == "__main__":
    emit()
