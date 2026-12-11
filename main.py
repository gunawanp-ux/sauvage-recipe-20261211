"""Sauvage at Home: one DIY recipe (original, inspired by public notes)."""

import os

RECIPE = """SAUVAGE-INSPIRED EDT, 30 ml at 15% (original formula, not Dior's)
Concentrate 4.5 ml: Calabrian bergamot EO (FCF) 1.35 ml (30%), ambroxan 10% in DPG 1.80 ml (40%), lavender EO 0.68 ml (15%), Sichuan pepper EO 0.23 ml (5%), star anise EO 0.14 ml (3%), vanilla absolute 10% 0.30 ml (7%).
Mix in a glass beaker, base first: ambroxan + vanilla, stir 1 min; add lavender, pepper, anise; bergamot last. Rest 24 h, then add 25.5 ml perfumer's alcohol (96% ethanol) = 15% strength.
Macerate sealed, dark and cool, 3-4 weeks; shake daily in week 1, then weekly. Chill 2 h, coffee-filter if cloudy; decant into an amber spray bottle. Too sharp? +0.2 ml lavender; too flat? +0.2 ml bergamot.
Safety: patch-test on inner elbow, wait 24 h, stop if itching/redness. Alcohol is flammable: no flames, ventilate, wear gloves. Keep from eyes, children, pets; store upright, cool, dark. FCF bergamot avoids sun-sensitivity; never on broken skin."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
