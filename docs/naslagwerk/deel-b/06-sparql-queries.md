# 6 SPARQL-queries

## Doel

Na dit hoofdstuk bewaar je SPARQL-queries als bestanden in Git. Je voert ze reproduceerbaar uit, legt de verwachte uitkomst vast en laat wijzigingen reviewen.

## Uitleg

Een query bepaalt wat een rapport, dashboard of koppeling laat zien. Wijzigt een query ongemerkt, dan wijzigt het resultaat ongemerkt. Daarom hoort een query onder versiebeheer, net als de data.

Afspraken:

- Eén query per bestand, met de extensie `.rq`, in de map `queries/`.
- Een kopregel met doel en eigenaar. Datum en auteur van wijzigingen hoef je niet op te schrijven. Git weet die.
- Naam van het bestand zegt wat de query doet: `concepten-zonder-definitie.rq`.
- Leg de verwachte uitkomst vast in `tests/verwacht/`.

Voor het uitvoeren heb je drie routes:

| Route | Gebruik je voor | Voorbeeld |
| --- | --- | --- |
| Apache Jena `arq` | Een lokaal bestand | `arq --data bestand.ttl --query vraag.rq` |
| `curl` | Een SPARQL-endpoint | `curl --data-urlencode query@vraag.rq url` |
| Python met `rdflib` | Scripts en ETL | `graph.query(tekst)` |

## Voorbeeldcommando's

### Een query als bestand

Maak `queries/concepten-zonder-definitie.rq`:

```sparql
# Doel:    Concepten in de thesaurus Ambachten zonder definitie
# Eigenaar: team Thesauri
# Uitvoer: concept (URI) en prefLabel (nl), gesorteerd op label

PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?label
WHERE {
  ?concept a skos:Concept ;
           skos:prefLabel ?label .
  FILTER (lang(?label) = "nl")
  FILTER NOT EXISTS { ?concept skos:definition ?definitie }
}
ORDER BY ?label
```

### Uitvoeren op een lokaal bestand

```
arq --data thesaurus/ambachten.ttl --query queries/concepten-zonder-definitie.rq
```

Met de thesaurus uit hoofdstuk 4 zie je vier concepten zonder definitie. De opmaak verschilt iets per versie van Jena.

```
------------------------------------------------------------------------
| concept                                        | label               |
========================================================================
| <https://example.org/ambachten/glazenier>      | "glazenier"@nl      |
| <https://example.org/ambachten/metaalbewerker> | "metaalbewerker"@nl |
| <https://example.org/ambachten/timmerman>      | "timmerman"@nl      |
| <https://example.org/ambachten/wagenmaker>     | "wagenmaker"@nl     |
------------------------------------------------------------------------
```

### Uitvoeren op een endpoint

De URL hieronder is fictief.

```
curl -s -H "Accept: text/csv" \
  --data-urlencode "query@queries/concepten-zonder-definitie.rq" \
  https://example.org/sparql
```

```
concept,label
https://example.org/ambachten/glazenier,glazenier
https://example.org/ambachten/metaalbewerker,metaalbewerker
https://example.org/ambachten/timmerman,timmerman
https://example.org/ambachten/wagenmaker,wagenmaker
```

### De verwachte uitkomst vastleggen

```
mkdir -p tests/verwacht
arq --data thesaurus/ambachten.ttl \
    --query queries/concepten-zonder-definitie.rq \
    --results=CSV > tests/verwacht/concepten-zonder-definitie.csv
git add queries tests
git commit -m "Voeg query concepten zonder definitie toe met verwachte uitkomst"
```

Later controleer je of de uitkomst nog klopt:

```
arq --data thesaurus/ambachten.ttl \
    --query queries/concepten-zonder-definitie.rq \
    --results=CSV | diff - tests/verwacht/concepten-zonder-definitie.csv \
    && echo "Uitkomst klopt"
```

```
Uitkomst klopt
```

Levert `diff` regels op, dan is er iets veranderd. Dat is niet erg. Het is een signaal om te beoordelen of de wijziging bedoeld is.

### Een querywijziging laten reviewen

Werk op een branch, net als bij data (hoofdstuk 4 en 5):

```
git switch -c query-definitie-in-alle-talen
# pas de query aan
git commit -am "Query: toon concepten zonder definitie in elke taal"
git push -u origin query-definitie-in-alle-talen
```

Zet in de pull request het resultaat vóór en na de wijziging:

```markdown
## Wat verandert er
De query toont nu concepten zonder definitie in elke taal.

## Resultaat
Voor: 4 rijen. Na: 4 rijen. Geen verschil met de huidige data.

## Controle
`tests/verwacht/concepten-zonder-definitie.csv` is bijgewerkt.
```

## Praktijkvoorbeeld: controlequeries

Een verzameling vaste vragen aan je data is een eenvoudige kwaliteitscontrole. Elke vraag is een bestand. Een lege uitkomst is goed.

| Bestand | Vraag |
| --- | --- |
| `concepten-zonder-definitie.rq` | Welke concepten missen een definitie? |
| `concepten-zonder-nl-label.rq` | Welke concepten missen een Nederlands prefLabel? |
| `dubbele-preflabels.rq` | Welke concepten delen hetzelfde prefLabel? |
| `concepten-zonder-schema.rq` | Welke concepten horen bij geen enkele thesaurus? |

Voorbeeld `queries/concepten-zonder-nl-label.rq`:

```sparql
# Doel:    Concepten zonder Nederlands prefLabel
# Eigenaar: team Thesauri

PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept
WHERE {
  ?concept a skos:Concept .
  FILTER NOT EXISTS {
    ?concept skos:prefLabel ?label .
    FILTER (lang(?label) = "nl")
  }
}
```

In hoofdstuk 13 laat je GitHub deze queries bij elke pull request automatisch draaien.

## Oefening

1. Maak de branch `query-concepten-zonder-altlabel`.
2. Schrijf `queries/concepten-zonder-altlabel.rq` met een kopregel en de query.
3. Voer de query uit met `arq` op `thesaurus/ambachten.ttl`.
4. Sla de uitkomst op in `tests/verwacht/concepten-zonder-altlabel.csv`.
5. Commit, push en open een pull request met het resultaat in de beschrijving.

Verwachte uitkomst bij de thesaurus uit hoofdstuk 4. Alleen `timmerman` heeft een altLabel. Je ziet vijf rijen: glazenier, metaalbewerker, schilder, smid en wagenmaker.

Controlevraag: waarom bewaar je de verwachte uitkomst naast de query?

Antwoord: elke wijziging aan query of data die de uitkomst verandert, valt meteen op. De diff in de pull request laat zien welke rijen erbij of weg zijn.
