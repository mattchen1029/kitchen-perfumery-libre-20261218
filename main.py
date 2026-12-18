"""Write a short Libre-inspired DIY perfume recipe."""

import os

ENTRY = """Libre-inspired kitchen perfume (original, one 10.00 g bottle)
Top: lavender oil 0.50 g, mandarin oil 0.30 g, blackcurrant bud absolute 0.05 g, petitgrain oil 0.20 g
Heart: orange blossom absolute 0.15 g, jasmine absolute 0.10 g (lavender bridges both)
Base: synthetic musk 0.25 g, vanilla absolute 0.20 g, cedarwood oil 0.15 g, ambergris accord (ambroxan) 0.10 g
Carrier: perfumer's alcohol 8.00 g
Mix: Put alcohol in a glass spray bottle; add base, heart, then top, weighing each (0.01 g scale); cap and swirl until clear.
Macerate capped 14 days somewhere cool and dark, swirling daily in week one; rest 48 hours before use.
Safety: Patch-test one spray inside the elbow; wait 24 hours and stop if redness/itching appears. Avoid eyes/broken skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris"):
        assert note in ENTRY.lower(), note
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
