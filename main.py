#!/usr/bin/env python3
"""Write a short inspired-by kitchen perfumery recipe."""

import os

ENTRY = (
    "Good Girl, Inspired — Kitchen Perfume (20 g batch)\n"
    "Cosmetic-grade oils/absolutes only; weigh on a 0.1 g scale:\n"
    "Base: almond 0.6 g, tonka bean 0.6 g, vanilla 0.6 g.\n"
    "Middle: coffee 0.5 g, cacao 0.4 g.\n"
    "Floral heart: tuberose 0.7 g, jasmine sambac 0.6 g.\n"
    "Carrier: perfumer's alcohol 16.0 g. Total: 20.0 g.\n"
    "1) Tare a clean glass beaker. Add base, then coffee/cacao, then florals, "
    "taring between each. Thick vanilla/tonka: warm its closed bottle in warm, "
    "not hot, water first.\n"
    "2) Stir with a clean glass rod until even. Add alcohol slowly, stirring; "
    "never heat it or use a flame.\n"
    "3) Funnel into a clean amber spray bottle, cap, label date/ingredients, "
    "shake 10 seconds.\n"
    "4) Macerate cool and dark 14 days, shaking briefly every 2–3 days; this "
    "curing time makes it ready, weeks 3–4 rounder.\n"
    "Safety: patch-test one spray inside the elbow, wait 24 hours; stop if "
    "itching/redness appears. Keep off eyes/broken skin, away from flames and "
    "children. Do not drink."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
