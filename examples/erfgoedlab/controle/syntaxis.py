"""Controleer of alle .ttl- en .trig-bestanden te lezen zijn."""
import sys
from pathlib import Path
from rdflib import Dataset, Graph

root = Path(__file__).resolve().parent.parent
fouten = 0
for pad in sorted(root.rglob("*.ttl")) + sorted(root.rglob("*.trig")):
    if ".git" in pad.parts:
        continue
    try:
        if pad.suffix == ".ttl":
            Graph().parse(pad, format="turtle")
        else:
            Dataset().parse(pad, format="trig")
        print(f"ok      {pad.relative_to(root)}")
    except Exception as e:
        fouten += 1
        print(f"FOUT    {pad.relative_to(root)}: {e}")
sys.exit(1 if fouten else 0)
