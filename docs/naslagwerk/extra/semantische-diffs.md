# Semantische diffs

Git vergelijkt tekstregels. Twee Turtle-bestanden kunnen dezelfde triples bevatten en toch veel regels verschillen. Dit komt vooral door volgorde, opmaak en prefixen.

## Het probleem

Een export uit een beheertool of een script zet concepten soms in een andere volgorde. `git diff` toont dan tientallen wijzigingen. De betekenis is gelijk.

## Het gereedschap

In de sjabloonrepository staat `controle/rdf-diff.py`. Het leest twee bestanden als RDF-graaf en toont alleen verschillen in triples. Het gebruikt `rdflib`.

```
python -m pip install rdflib
python controle/rdf-diff.py oud.ttl nieuw.ttl
```

## Voorbeeld 1: alleen de volgorde is anders

Je exporteert de thesaurus opnieuw. Alle concepten staan in omgekeerde volgorde. Een tekstvergelijking toont ruim vijftig regels verschil. De semantische vergelijking:

```
Geen verschil in betekenis.
```

Het script sluit af met exitcode 0.

## Voorbeeld 2: één definitie is gewijzigd

```
- ex:timmerman skos:definition "Ambachtsman die hout bewerkt voor gebouwen en meubels."@nl
+ ex:timmerman skos:definition "Ambachtsman die hout bewerkt."@nl

1 verwijderd, 1 toegevoegd, 23 ongewijzigd.
```

Het script sluit af met exitcode 1. Daardoor kun je het in een automatische controle gebruiken.

## Blanknodes

Een blanknode heeft geen vaste naam. `rdflib` vergelijkt grafen met blanknodes als geheel, zodat gelijke structuren als gelijk tellen. Het script gebruikt daarvoor `rdflib.compare`. Bij grote grafen met veel blanknodes kan dit traag zijn.

## Een stabiele serialisatie

Voorkom het probleem door elke export op dezelfde manier te schrijven:

- Sorteer de triples en schrijf één eigenschap per regel.
- Gebruik altijd dezelfde prefixen en volgorde.
- Leg de afspraak vast in het script of in `CONTRIBUTING.md`.

Met Apache Jena kun je dit doen met `riot`. Controleer de opties van jouw versie met `riot --help`.

## Andere hulpmiddelen

| Hulpmiddel | Voor wat |
| --- | --- |
| `rdflib.compare` | Vergelijken van grafen in Python |
| Apache Jena `riot` | Syntaxiscontrole en herschrijven |
| SPARQL-queries op twee versies | Gericht verschil, bijvoorbeeld alle gewijzigde definities |

## Wanneer gebruik je het?

- Bij een export uit een beheertool.
- Bij een review van een pull request met veel regelwijzigingen.
- Bij het testen van een ETL-script: is de uitvoer na een aanpassing gelijk gebleven?
