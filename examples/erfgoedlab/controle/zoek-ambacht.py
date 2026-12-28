"""Zoek voorwerpen via een label in de thesaurus.

Gebruik:
    python controle/zoek-ambacht.py thesaurus/ambachten.ttl hoefsmid

Het script laadt de thesaurus en data/objecten.trig, zoekt op voorkeurs- en
alternatieve labels (nl) en toont de voorwerpen die rechtstreeks aan het
gevonden concept gekoppeld zijn. Zo ziet een zoekdienst jouw thesaurus.
"""
import sys
from pathlib import Path

from rdflib import Dataset, Literal

if len(sys.argv) != 3:
    sys.exit("Gebruik: python controle/zoek-ambacht.py <thesaurus.ttl> <zoekterm>")

thesaurus, term = sys.argv[1], sys.argv[2]
data = Path(__file__).resolve().parent.parent / "data" / "objecten.trig"

ds = Dataset()
ds.parse(str(data), format="trig")
ds.default_graph.parse(thesaurus, format="turtle")

QUERY = """
PREFIX ex:   <https://example.org/ambachten/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT DISTINCT ?voorwerp ?ambacht WHERE {
  ?ambacht (skos:prefLabel|skos:altLabel) ?term .
  GRAPH ex:graph-objecten {
    ?voorwerp ex:vervaardigdDoor ?ambacht .
  }
}
"""

rijen = list(ds.query(QUERY, initBindings={"term": Literal(term, lang="nl")}))
if not rijen:
    print("Geen resultaat.")
for voorwerp, ambacht in rijen:
    print(f"{voorwerp.n3(ds.namespace_manager)} via {ambacht.n3(ds.namespace_manager)}")
