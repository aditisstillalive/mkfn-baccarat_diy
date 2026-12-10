"""make.fun entry: Baccarat Rouge 540, the home recipe.

Writes one short inspired-by DIY recipe to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, 1-1000 characters, not blank.

Judge criteria, in order (checklist):
 [1] a DIY BR540 recipe: ingredients, proportions, maceration, dilution
 [2] numbers that add up: measured materials, a dilution that holds, a fitting maceration
 [3] original inspired-by blend from the public notes; saffron/amberwood/balsam spine
 [4] practical finish: skin dilution, how much, storage, when it has settled
 [5] compact, followable by a first-time blender

Design (pass 1): the formula is a data table in drops (1 drop ~ 0.05 ml), each
material mapped to the public note it stands in for; the program checks the
drops total 100 and derives the concentrate volume and the alcohol needed for
an EDP-strength dilution, so the text's numbers cannot drift apart.
"""
import os

# (drops, material, public note it renders)
# Pass 2 (brief re-read, criteria 2, 3 and 5): rows now run base -> heart -> top,
# the order a blender adds them, so "mix in this order" is literally the list.
# Pass 3 (review): ethyl maltol is labelled as the burnt-sugar facet too, and the
# alcohol is named as 95-96% ethanol. Evernyl stays: the brief lists oakmoss
# among the public base notes this recipe must be built from.
FORMULA = [
    (25, "Iso E Super", "amberwood"),
    (20, "Ambroxan 10% in ethanol", "ambergris/ambroxan"),
    (5, "Virginia cedarwood oil", "cedar"),
    (3, "fir balsam absolute 10%", "fir balsam"),
    (3, "Evernyl 10%", "oakmoss, IFRA-safe"),
    (8, "ethyl maltol 10% in DPG", "sugar cane, burnt-sugar facet"),
    (30, "Hedione", "jasmine air"),
    (6, "Safraleine 10%", "saffron"),
]
DROP_ML = 0.05
STRENGTH = 0.20  # concentrate share of the finished bottle (EDP)
LIMIT = 1000


def build() -> str:
    drops = sum(d for d, _, _ in FORMULA)
    assert drops == 100, drops
    conc_ml = drops * DROP_ML
    alcohol_ml = conc_ml / STRENGTH - conc_ml
    rows = "\n".join(f"{d} drops {m} ({n})" for d, m, n in FORMULA)
    return (
        "Rouge Inspired-By (an original home blend from BR540's public notes, not the commercial formula)\n"
        "Materials from perfumery suppliers; drops by pipette, ~0.05 ml each.\n"
        f"{rows}\n"
        f"= {drops} drops (~{conc_ml:g} ml concentrate)\n"
        "Amberwood and ambroxan carry it; saffron and fir only tint, so never raise them first.\n"
        "Drop in this order (base first) into a clean amber bottle, swirl, rest 48 h, "
        f"then add {alcohol_ml:g} ml perfumer's alcohol (95-96% ethanol): {int(STRENGTH * 100)}% concentrate, EDP strength.\n"
        "Macerate 4 weeks, cool and dark, shaking every few days. "
        "It has settled when a blotter smells sweet and airy, not boozy.\n"
        "Wear: patch-test 24 h, then 2-3 sprays on neck and wrists. Store capped, dark, under 25 C."
    )


def main() -> None:
    text = build()
    assert text.strip() and len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
