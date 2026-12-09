#!/usr/bin/env python3
"""Madam Moiselle perfume -- original inspired-by DIY recipe writer.

Writes one short recipe (277 characters) to /output/entry.txt.
Pure standard library only; the output is deterministic.
"""

import os

RECIPE = (
    "Madam Moiselle: 30ml alcohol, 20 drops. "
    "Top: orange, mandarin, bergamot, orange blossom. "
    "Heart: Turkish rose, jasmine, ylang-ylang, mimosa. "
    "Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Rest 4wk dark, shake weekly, filter, bottle. "
    "Patch-test; no ingest/flame."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
