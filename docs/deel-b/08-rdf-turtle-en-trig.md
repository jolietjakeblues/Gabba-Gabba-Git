# 8 RDF, Turtle en TriG

## Doel

Na dit hoofdstuk kies je per bestand de juiste RDF-serialisatie. Je beheert een dataset met named graphs in TriG, houdt diffs leesbaar en controleert de syntaxis vóór elke commit.

## Uitleg

RDF is een datamodel. Turtle, TriG en N-Triples zijn manieren om dat model als tekst op te schrijven. Git vergelijkt tekst per regel. De keuze van de serialisatie bepaalt dus hoe bruikbaar je diffs zijn.

| Formaat | Extensie | Named graphs | Per regel | Gebruik |
| --- | --- | --- | --- | --- |
| Turtle | `.ttl` | Nee | Soms meerdere triples | Handmatig bewerken, thesauri, ontologieën |
| TriG | `.trig` | Ja | Soms meerdere triples | Handmatig bewerken met named graphs |
| N-Triples | `.nt` | Nee | Eén triple | Gegenereerde data, vergelijken |
| N-Quads | `.nq` | Ja | Eén quad | Gegenereerde data met named graphs |
| JSON-LD | `.jsonld` | Ja | Nee | Webtoepassingen en API's |

Drie afspraken:

- Kies per bestand één formaat en schrijf het altijd met dezelfde tool weg.
- Gebruik Turtle of TriG voor wat mensen bewerken. Gebruik N-Triples of N-Quads voor wat machines maken.
- Vermijd blank nodes in bestanden onder versiebeheer. Hun namen veranderen bij elke export. Geef resources een eigen URI.

## Voorbeeldcommando's

### Een dataset met named graphs

Maak `data/objecten.trig`. Elke graph heeft een eigen herkomst: de beschrijving van een object staat los van wat je over de herkomst weet.

```trig
@prefix ex:  <https://example.org/ambachten/> .
@prefix dct: <http://purl.org/dc/terms/> .

<https://example.org/graph/objecten> {
    <https://example.org/object/1> a ex:Object ;
        dct:title "Smidse gereedschapskist"@nl ;
        ex:ambacht ex:smid .
}

<https://example.org/graph/herkomst> {
    <https://example.org/object/1> dct:provenance "Schenking 1952"@nl .
}
```

Controleer de syntaxis:

```
riot --validate data/objecten.trig
```

Geen uitvoer betekent: geldig.

### Omzetten naar N-Quads

```
riot --output=nquads data/objecten.trig | LC_ALL=C sort
```

```
<https://example.org/object/1> <http://purl.org/dc/terms/provenance> "Schenking 1952"@nl <https://example.org/graph/herkomst> .
<https://example.org/object/1> <http://purl.org/dc/terms/title> "Smidse gereedschapskist"@nl <https://example.org/graph/objecten> .
<https://example.org/object/1> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <https://example.org/ambachten/Object> <https://example.org/graph/objecten> .
<https://example.org/object/1> <https://example.org/ambachten/ambacht> <https://example.org/ambachten/smid> <https://example.org/graph/objecten> .
```

Tel de regels om te zien hoeveel quads er zijn:

```
riot --output=nquads data/objecten.trig | wc -l
```

```
4
```

### Een wijziging in de diff

Wijzig de titel in `Smidse gereedschapskist met hamers`. De diff laat één regel zien, omdat elke eigenschap op een eigen regel staat:

```
git diff
```

Git toont alleen de gewijzigde regel, met een paar regels context eromheen:

```
-        dct:title "Smidse gereedschapskist"@nl ;
+        dct:title "Smidse gereedschapskist met hamers"@nl ;
```

Houd elke eigenschap op een eigen regel. Zet dus niet meerdere eigenschappen achter elkaar op één regel. Dan zie je in de diff precies wat er is veranderd.

### Syntaxis controleren vóór elke commit

Met een hook voorkom je dat ongeldige RDF in je geschiedenis komt. Een hook is een script dat Git automatisch uitvoert.

Maak `.githooks/pre-commit`:

```
#!/bin/sh
# Controleer alle gestagede Turtle- en TriG-bestanden.
for f in $(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(ttl|trig)$'); do
  riot --validate "$f" || exit 1
done
```

Activeer de map en maak het script uitvoerbaar:

```
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
```

De map `.githooks/` zit in de repository, dus je collega's kunnen dezelfde controle aanzetten met `git config core.hooksPath .githooks`. De standaardmap `.git/hooks/` wordt niet gedeeld.

Is een bestand ongeldig, dan toont `riot` een foutmelding met regel en kolom en breekt Git de commit af.

### Grote bestanden

| Grootte | Aanpak |
| --- | --- |
| Tot ongeveer 10 MB | Gewoon in Git |
| Ongeveer 10 tot 100 MB | Splits per onderwerp of gebruik Git LFS |
| Vanaf 100 MiB | Niet in Git. GitHub weigert dit. Zet het bestand bij een release |

De grenzen tot 100 MiB zijn een richtlijn, behalve de grens van GitHub zelf. Git LFS bewaart grote bestanden buiten de gewone geschiedenis.

```
git lfs install
git lfs track "data/*.nq.gz"
git add .gitattributes
```

```
Git LFS initialized.
Tracking "data/*.nq.gz"
```

## Praktijkvoorbeeld: een graph per bron

Zet gegevens uit verschillende bronnen in eigen named graphs, en liefst ook in eigen bestanden.

| Bestand | Graph | Eigenaar |
| --- | --- | --- |
| `data/graph-objecten.trig` | `https://example.org/graph/objecten` | Collectiebeheer |
| `data/graph-herkomst.trig` | `https://example.org/graph/herkomst` | Registratie |

Het voordeel zie je in een pull request. De reviewer van Collectiebeheer ziet alleen wijzigingen in zijn eigen bestand. In hoofdstuk 13 koppel je met `CODEOWNERS` elke map aan de juiste reviewer.

## Oefening

1. Maak `data/objecten.trig` met de inhoud hierboven en valideer met `riot --validate`.
2. Zet de dataset om naar N-Quads met `LC_ALL=C sort` en tel de regels.
3. Commit het bestand.
4. Wijzig de titel en bekijk `git diff`.
5. Maak de hook, activeer hem en voeg bewust een fout toe, bijvoorbeeld een afsluitende `}` minder. Probeer te committen.

Verwachte uitkomst van stap 2: `4`. Van stap 5: de commit wordt afgebroken en je ziet de foutmelding van `riot`.

Controlevraag: waarom zet je `LC_ALL=C` voor `sort`?

Antwoord: de sorteervolgorde hangt anders af van de taalinstelling van de computer. Zonder vaste instelling krijg je op twee computers een andere volgorde en dus verschillen die niemand heeft gemaakt.
