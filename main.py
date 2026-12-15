"""Kitchen Perfumery entry: an inspired-by La Vie Est Belle recipe.

Three original candidates were drafted in-session:
1. CHOSEN - "Pear over Praline": a 25 g alcohol spray. Every public note
   is present, each amount is weighable on a 0.1 g kitchen scale, the
   fragrance oils sum to exactly 5.0 g against 20.0 g perfumer's alcohol
   (a clean 20% blend a beginner can check), and base-heart-top mixing
   order plus a 14-day maceration reads like a real first blend.
2. REJECTED - a 10 g coconut-oil roller. At that size several notes fall
   to 0.1-0.2 g, hard to weigh accurately, and the oil base mutes the
   bright pear/blackcurrant opening that defines the inspiration.
3. REJECTED - a beeswax solid balm. Heating drives off the top notes,
   adds a burn risk for a first-timer, and loses the airy spray character
   the public notes promise.

The recipe is an original inspired-by blend from the public notes only;
it does not claim to reproduce the proprietary formula.
"""

import os

ENTRY = (
    "Pear-over-Praline (inspired by La Vie Est Belle, not its formula) - 25 g\n"
    "Use cosmetic-grade fragrance oils, not food flavourings. "
    "Tare a 30 ml glass bottle on a 0.1 g scale; weigh in, base "
    "first: praline 0.8 g, "
    "vanilla 0.7 g, tonka bean 0.5 g, patchouli 0.3 g; then heart: jasmine "
    "0.7 g, iris 0.5 g, orange blossom 0.5 g; then top: pear 0.6 g, "
    "blackcurrant 0.4 g. Swirl 10 seconds, add perfumer's alcohol 20.0 g, "
    "cap, and roll gently 30 seconds (oils 5.0 g + alcohol 20.0 g = 25.0 g). "
    "Label with the date; rest capped in a dark cupboard 14 days, rolling "
    "once daily for the first 7, then sniff on paper, not skin. Too sweet? "
    "Next batch, move 0.1 g from praline to iris.\n"
    "Patch test: dab a little on your inner elbow, wait 24 hours, and do "
    "not wear it if redness or itching appears."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
