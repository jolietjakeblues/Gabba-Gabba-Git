"""Vergelijk twee RDF-bestanden op betekenis, niet op tekstregels.

Gebruik: python controle/rdf-diff.py oud.ttl nieuw.ttl

Volgorde, opmaak en prefixen maken niet uit. Alleen echte
toegevoegde of verwijderde triples worden getoond.
"""
import sys
from pathlib import Path
from rdflib import Graph
from rdflib.compare import graph_diff, to_isomorphic


def lees(pad):
    return Graph().parse(pad, format="trig" if str(pad).endswith(".trig") else "turtle")


if len(sys.argv) != 3:
    sys.exit(__doc__)

oud, nieuw = lees(Path(sys.argv[1])), lees(Path(sys.argv[2]))
gelijk, alleen_oud, alleen_nieuw = graph_diff(to_isomorphic(oud), to_isomorphic(nieuw))

for naam, g, teken in (("Verwijderd", alleen_oud, "-"), ("Toegevoegd", alleen_nieuw, "+")):
    for s, p, o in sorted(g):
        print(f"{teken} {s.n3(nieuw.namespace_manager)} {p.n3(nieuw.namespace_manager)} {o.n3(nieuw.namespace_manager)}")

if not alleen_oud and not alleen_nieuw:
    print("Geen verschil in betekenis.")
    sys.exit(0)
print(f"\n{len(alleen_oud)} verwijderd, {len(alleen_nieuw)} toegevoegd, {len(gelijk)} ongewijzigd.")
sys.exit(1)
