"""Zet bronnen/ambachten.csv om naar thesaurus/ambachten-import.ttl."""
import csv
from pathlib import Path
from rdflib import Graph, Literal, Namespace
from rdflib.namespace import RDF, SKOS

EX = Namespace("https://example.org/ambachten/")
root = Path(__file__).resolve().parent.parent

g = Graph()
g.bind("ex", EX)
g.bind("skos", SKOS)

with open(root / "bronnen" / "ambachten.csv", encoding="utf-8", newline="") as f:
    for rij in csv.DictReader(f):
        concept = EX[rij["id"]]
        g.add((concept, RDF.type, SKOS.Concept))
        g.add((concept, SKOS.inScheme, EX.schema))
        g.add((concept, SKOS.prefLabel, Literal(rij["label"], lang="nl")))
        g.add((concept, SKOS.definition, Literal(rij["definitie"], lang="nl")))

uit = root / "thesaurus" / "ambachten-import.ttl"
g.serialize(destination=uit, format="turtle")
print(f"{len(g)} triples geschreven naar {uit.relative_to(root)}")
