# 11 ETL-scripts

## Doel

Na dit hoofdstuk beheer je een ETL-script onder versiebeheer. Je weet welke bestanden erin horen, hoe je een herhaalbare omzetting controleert en hoe je geheimen buiten Git houdt.

## Uitleg

ETL staat voor extract, transform, load. Je haalt gegevens uit een bron, zet ze om en schrijft het resultaat weg. In dit hoofdstuk is dat een script dat een CSV-bestand omzet naar een SKOS-thesaurus in Turtle.

Een ETL-script hoort bij je data, net als een query. Wijzigt het script, dan wijzigt het resultaat. Daarom wil je weten:

- welke versie van het script welk resultaat maakte,
- of een tweede run hetzelfde resultaat geeft,
- dat geen wachtwoorden of tokens in de geschiedenis staan.

## Voorbeeldcommando's

### De bron en het script

Maak `bronnen/ambachten.csv`:

```
id,label,definitie
smid,smid,Ambachtsman die metaal smeedt.
wagenmaker,wagenmaker,
timmerman,timmerman,Ambachtsman die houten constructies maakt.
```

Maak `etl/csv_naar_ttl.py`:

```python
"""Zet bronnen/ambachten.csv om naar SKOS in Turtle."""
import csv
import sys

from rdflib import Graph, Literal, Namespace, RDF
from rdflib.namespace import SKOS

EX = Namespace("https://example.org/ambachten/")
BRON = "bronnen/ambachten.csv"
DOEL = "thesaurus/ambachten-import.ttl"


def main():
    g = Graph()
    g.bind("ex", EX)
    g.bind("skos", SKOS)
    g.add((EX.schema, RDF.type, SKOS.ConceptScheme))
    g.add((EX.schema, SKOS.prefLabel, Literal("Ambachten", lang="nl")))

    with open(BRON, newline="", encoding="utf-8") as f:
        for rij in csv.DictReader(f):
            concept = EX[rij["id"]]
            g.add((concept, RDF.type, SKOS.Concept))
            g.add((concept, SKOS.inScheme, EX.schema))
            g.add((concept, SKOS.prefLabel, Literal(rij["label"], lang="nl")))
            if rij["definitie"]:
                g.add((concept, SKOS.definition, Literal(rij["definitie"], lang="nl")))

    g.serialize(destination=DOEL, format="turtle")
    print(f"{len(g)} triples geschreven naar {DOEL}")


if __name__ == "__main__":
    sys.exit(main())
```

### Een eigen omgeving en vaste versies

Gebruik een virtuele omgeving, zodat het script bij iedereen met dezelfde bibliotheken draait.

```
python -m venv .venv
source .venv/bin/activate
pip install rdflib
pip freeze > requirements.txt
```

Op Windows activeer je met `.venv\Scripts\activate`. De map `.venv/` staat al in `.gitignore`.

Een voorbeeld van `requirements.txt`. De versienummers zijn bij jou anders:

```
isodate==0.6.1
pyparsing==3.1.2
rdflib==7.0.0
```

Het bestand legt de versies vast. Commit het.

### Draaien en controleren

```
python etl/csv_naar_ttl.py
```

```
13 triples geschreven naar thesaurus/ambachten-import.ttl
```

Controleer of een tweede run hetzelfde bestand geeft. Dat noem je herhaalbaar.

```
git add thesaurus/ambachten-import.ttl
python etl/csv_naar_ttl.py
git diff --exit-code && echo "Stabiel: tweede run geeft hetzelfde bestand"
```

```
13 triples geschreven naar thesaurus/ambachten-import.ttl
Stabiel: tweede run geeft hetzelfde bestand
```

Geeft `git diff` wel regels, dan is het resultaat niet stabiel. Dat komt meestal door een willekeurige volgorde of een tijdstempel in de uitvoer.

### Bron en resultaat samen vastleggen

Wijzig de bron, draai het script en commit beide in één commit.

```
git add bronnen/ambachten.csv thesaurus/ambachten-import.ttl
git commit -m "Voeg metaalbewerker toe aan bron en genereer thesaurus opnieuw"
```

In de pull request ziet de reviewer de wijziging in de bron en wat die in het resultaat betekent.

### Geheimen buiten Git houden

Heeft je script een token of wachtwoord nodig, bijvoorbeeld voor een API? Zet dat in een bestand `.env` dat in `.gitignore` staat. Lees het in het script uit de omgeving:

```python
import os

token = os.environ["API_TOKEN"]
```

Is er toch een geheim gecommit? Doe dit direct:

1. Trek het token in bij de dienst die het uitgaf. Dit is de enige maatregel die echt helpt.
2. Zoek wanneer het is toegevoegd: `git log -S"API_TOKEN" --oneline`.
3. Maak een nieuw token en zet het in `.env`.

Verwijderen uit de geschiedenis is ingewikkeld en onvoldoende. Wie de repository al heeft gekopieerd, heeft het geheim nog.

### Periodiek draaien met GitHub Actions

Maak `.github/workflows/etl.yml`. Het script draait elke maandag en wanneer je het handmatig start. Daarna controleert het of het gecommitte resultaat nog overeenkomt met wat het script nu maakt.

```yaml
name: ETL ambachten

on:
  workflow_dispatch:
  schedule:
    - cron: "0 5 * * 1"

jobs:
  etl:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python etl/csv_naar_ttl.py
      - name: Controleer dat het resultaat niet afwijkt
        run: git diff --exit-code
```

De tijd in `cron` is UTC. `0 5 * * 1` is maandag om 05:00 UTC.

## Praktijkvoorbeeld: wat hoort in Git

| Onderdeel | In Git? | Opmerking |
| --- | --- | --- |
| Script | Ja | De kern |
| `requirements.txt` | Ja | Legt versies vast |
| Kleine bron (CSV) | Ja | Dan hoort resultaat bij bron |
| Resultaat dat je levert | Ja | Zo review je het echte resultaat |
| Tussenresultaten | Nee | Zet in `etl/uitvoer/`, staat in `.gitignore` |
| Tokens en wachtwoorden | Nee | `.env`, nooit committen |
| Grote dumps | Nee | Bij een release (hoofdstuk 13) |

## Oefening

1. Maak de CSV, het script en de virtuele omgeving. Draai het script.
2. Controleer met `git diff --exit-code` dat een tweede run hetzelfde geeft.
3. Commit script, `requirements.txt`, bron en resultaat.
4. Voeg een regel `metaalbewerker,metaalbewerker,` aan de CSV toe. Draai het script opnieuw.
5. Bekijk `git diff --stat` en commit bron en resultaat samen.

Verwachte uitvoer van stap 2: `13 triples geschreven naar thesaurus/ambachten-import.ttl` en daarna `Stabiel: tweede run geeft hetzelfde bestand`. Na stap 4 meldt het script `15 triples geschreven naar thesaurus/ambachten-import.ttl`.

Controlevraag: waarom commit je zowel de CSV als het gegenereerde Turtle-bestand?

Antwoord: met beide in Git hoort elk resultaat bij zijn bron. De reviewer beoordeelt wat er echt verandert in de thesaurus, niet alleen wat er in de CSV staat.
