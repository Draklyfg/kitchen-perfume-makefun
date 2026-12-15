import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle

Original blend from public notes only, not the proprietary formula. Use fragrance oils (patchouli essential oil), a 0.1 g scale, and a clean glass jar. Bright fruit opens; powdery florals meet warm praline-vanilla.

Top: blackcurrant 0.8 g, pear 0.7 g.
Heart: iris 1.0 g, jasmine 1.2 g, orange blossom 0.8 g.
Base: praline 1.8 g, vanilla 1.7 g, patchouli 1.0 g, tonka 1.0 g.
Carrier: perfumer's alcohol 90.0 g.

Concentrate: 10.0 g. Finished: 100.0 g at 10% dilution.

Stir oils, add alcohol slowly, cap, shake 30 seconds. Macerate 14 days in a cool dark cupboard, shaking daily. Rest 2 days, coffee-filter if cloudy, then bottle in a sprayer.

Safety: patch-test a drop on your inner elbow for 24 hours; do not use if irritation occurs."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
