# erfgoedlab

Een fictieve oefenrepository bij de handleiding [Gabba Gabba Git](https://jolietjakeblues.github.io/Gabba-Gabba-Git/). Alle data is verzonnen (`https://example.org/ambachten/`).

## Inhoud

| Map of bestand | Inhoud |
| --- | --- |
| `thesaurus/ambachten.ttl` | SKOS-thesaurus over ambachten |
| `shapes/concept-shape.ttl` | SHACL-regels voor concepten |
| `ontologie/ambacht-ontologie.ttl` | Kleine OWL-ontologie |
| `data/objecten.trig` | Voorwerpen in een named graph |
| `queries/` | SPARQL-queries |
| `bronnen/ambachten.csv` en `etl/csv_naar_ttl.py` | Brongegevens en script dat ze omzet naar Turtle |
| `controle/syntaxis.py` | Controleert of alle `.ttl`- en `.trig`-bestanden te lezen zijn |
| `controle/rdf-diff.py` | Vergelijkt twee RDF-bestanden op betekenis |
| `controle/test-oefeningen.py` | Test de voorbeelden uit hoofdstuk 1 en 2 met echte Git-uitvoer |
| `oefeningen/maak-conflict.py` | Maakt een oefenrepository met een mergeconflict |
| `dot-github/workflows/valideer.yml` | Automatische controle. Hernoem `dot-github` naar `.github` |

## Gebruiken als sjabloon

1. Maak op GitHub een nieuwe repository met deze bestanden.
2. Zet in Settings, General de optie "Template repository" aan.
3. Hernoem de map `dot-github` naar `.github`, zodat de controle draait.
4. Collega's klikken op "Use this template" en beginnen met werkende bestanden.

## Controleren

```
python -m pip install -r requirements.txt
python controle/syntaxis.py
pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

Verwacht: vier keer `ok`, en `Conforms: True` met één waarschuwing over `ex:schilder`. Dat concept heeft bewust geen definitie.
