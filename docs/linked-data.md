# Git voor linked data

Git vergelijkt tekstregels, geen RDF-grafen. Twee Turtle-bestanden kunnen dezelfde triples bevatten maar anders zijn geordend. Een kleine tekstwijziging kan ook een grote semantische verandering betekenen.

## Voorbeeld: SKOS

```turtle
ex:baksteen a skos:Concept ;
    skos:prefLabel "baksteen"@nl ;
    skos:definition "Gebakken bouwsteen van klei."@nl .
```

Verander een definitie zonder de concept-URI te wijzigen wanneer de identiteit gelijk blijft. Leg inhoudelijke wijzigingen uit in de pull request.

## Kwaliteitscontrole

Installeer optioneel RDFLib en pySHACL:

```bash
python -m pip install rdflib pyshacl
python -c "from rdflib import Graph; Graph().parse('examples/materialen.ttl', format='turtle')"
pyshacl -s examples/validatie.ttl -df turtle examples/materialen.ttl
```

Een geslaagde parse controleert syntaxis, SHACL controleert vastgelegde voorwaarden. Geen van beide bewijst automatisch dat een definitie inhoudelijk juist is.

## Governance

Leg beheerrollen, reviewcriteria, licenties, URI-beleid en releaseafspraken vast. Gebruik Git vooral voor tekstuele bronbestanden en reproduceerbare exports. Grote datasets en vertrouwelijke gegevens vereisen een afzonderlijke afweging.
