"""Sauvage at Home: one DIY recipe entry.

Writes the recipe to /output/entry.txt (and $MAKEFUN_OUTPUT_DIR/entry.txt
when set), prints it, and reads it back to assert the gate file is correct.
"""

import os

RECIPE = """Sauvage at Home - a 15 ml extrait, built base-up so the bergamot goes in last and stays bright.

Concentrate, 3.0 ml total, by 1 ml pipette into a dark glass vial:
Base: ambroxan 10% in DPG 1.20 ml; vanilla tincture 10% 0.30 ml.
Heart: lavender oil 0.45 ml; Sichuan pepper oil 0.30 ml; star anise oil 0.15 ml.
Top: Calabrian bergamot FCF oil 0.60 ml, last.
Stir 30 seconds per layer. Macerate capped 14 days in a dark cupboard, shaking 10 seconds daily the first week.
Dilute the 3.0 ml concentrate into 12 ml perfumer's alcohol (190 proof) = 15 ml at 20%, extrait strength. Rest 7 more days; if cloudy, chill 24 hours and coffee-filter into a spray bottle.
On a blotter: bergamot-pepper fizz for 10 minutes, lavender heart by 30, ambroxan-vanilla skin scent at hour 3.
Safety: patch-test the inner elbow, wait 24 hours; alcohol is flammable - no flame nearby, ventilate while mixing; store dark and cool, labelled with the date. FCF bergamot avoids regular bergamot's sunburn risk.
"""


def output_paths():
    paths = ["/output/entry.txt"]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.insert(0, os.path.join(out_dir, "entry.txt"))
    return paths


def main():
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    for path in output_paths():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        with open(path, encoding="utf-8") as fh:
            assert fh.read() == text, path
    print(text, end="")
    print(f"[entry.txt written: {len(text.strip())} chars]")


if __name__ == "__main__":
    main()
