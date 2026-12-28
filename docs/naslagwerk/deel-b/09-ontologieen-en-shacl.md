# 9 Ontologieën en SHACL-validatie

## Doel

Na dit hoofdstuk beheer je een ontologie en SHACL-shapes onder versiebeheer. Je valideert je data lokaal met `pyshacl` en laat GitHub dat bij elke pull request automatisch doen.

## Uitleg

Een ontologie beschrijft de betekenis: klassen en eigenschappen. SHACL-shapes beschrijven de regels waaraan data moet voldoen: een label is verplicht, een URI heeft een vast patroon. Zet ze in aparte bestanden.

- De ontologie verandert zelden en heeft grote gevolgen. Een gewijzigde `rdfs:range` raakt alle data die de eigenschap gebruikt.
- Shapes veranderen vaker en verschillen per toepassing. Een regel aanscherpen kan bestaande data afkeuren.

Een validatie geeft een rapport:

| Onderdeel | Betekenis |
| --- | --- |
| `Conforms` | `True` als de data aan alle shapes voldoet |
| Severity | `sh:Violation` is een fout, `sh:Warning` een waarschuwing, `sh:Info` een mededeling |
| Focus Node | De resource die de regel overtreedt |
| Result Path | De eigenschap waar het misgaat |
| Message | De tekst uit `sh:message` |

De opdrachtregeltool geeft ook een afsluitcode. `0` betekent geslaagd, `1` betekent dat de data niet voldoet. Daarop kan GitHub Actions een controle laten slagen of mislukken.

## Voorbeeldcommando's

### De ontologie

Maak `ontologie/ambacht-ontologie.ttl`:

```turtle
@prefix ex:   <https://example.org/ambachten/> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

<https://example.org/ambachten/ontologie> a owl:Ontology ;
    owl:versionInfo "0.1.0" ;
    rdfs:label "Ambachtenontologie"@nl .

ex:Object a owl:Class ;
    rdfs:label "Object"@nl .

ex:ambacht a owl:ObjectProperty ;
    rdfs:label "ambacht"@nl ;
    rdfs:domain ex:Object ;
    rdfs:range skos:Concept .
```

### De shapes

Maak `shapes/concept-shape.ttl`:

```turtle
@prefix ex:   <https://example.org/ambachten/> .
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:ConceptShape a sh:NodeShape ;
    sh:targetClass skos:Concept ;
    sh:property [
        sh:path skos:prefLabel ;
        sh:minCount 1 ;
        sh:uniqueLang true ;
        sh:message "Elk concept heeft een prefLabel, maximaal één per taal."@nl ;
    ] ;
    sh:property [
        sh:path skos:definition ;
        sh:minCount 1 ;
        sh:severity sh:Warning ;
        sh:message "Concept heeft geen definitie."@nl ;
    ] .
```

Het prefLabel is verplicht. Een ontbrekende definitie is een waarschuwing.

### Lokaal valideren

```
pip install pyshacl
pyshacl -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

Met de thesaurus uit hoofdstuk 4 mist een definitie bij vier concepten. Ingekorte uitvoer. De precieze opmaak verschilt per versie van `pyshacl`.

```
Validation Report
Conforms: False
Results (4):
Constraint Violation in MinCountConstraintComponent (http://www.w3.org/ns/shacl#MinCountConstraintComponent):
	Severity: sh:Warning
	Focus Node: ex:glazenier
	Result Path: skos:definition
	Message: Concept heeft geen definitie.
...
```

Bekijk de afsluitcode:

```
echo $?
```

```
1
```

Wil je waarschuwingen toestaan en alleen op fouten laten mislukken? Gebruik dan `pyshacl --allow-warnings`. Kent jouw versie die optie niet, kijk dan in `pyshacl --help`.

Vul de ontbrekende definities aan. Dan:

```
Validation Report
Conforms: True
```

### Automatisch valideren met GitHub Actions

Maak `.github/workflows/valideer.yml`:

```yaml
name: Valideer linked data

on:
  pull_request:
  push:
    branches: [main]

jobs:
  shacl:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install pyshacl
      - name: Valideer de thesaurus tegen de shapes
        run: pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

Lees het zo:

- `on` bepaalt wanneer het draait: bij elke pull request en bij elke push naar `main`.
- `runs-on` kiest een tijdelijke Linux-machine bij GitHub.
- `steps` haalt je repository op, installeert Python en `pyshacl` en voert de validatie uit.

Commit het bestand en push. Open een pull request. Onder de beschrijving verschijnt een regel Checks met een groen vinkje of een rood kruisje. Klik op Details voor het rapport.

### Een shape aanscherpen

Je wilt dat een definitie verplicht wordt. Dat is een kleine wijziging in de diff:

```
-        sh:severity sh:Warning ;
+        sh:severity sh:Violation ;
```

Maar de gevolgen zijn groot: alle concepten zonder definitie falen nu. Doe deze wijziging daarom in dezelfde pull request als de ontbrekende definities. Dan blijft `main` altijd groen.

## Praktijkvoorbeeld: regels laten groeien

Begin met weinig regels en voeg er toe als je een fout twee keer tegenkomt.

| Regel | Shape | Ernst |
| --- | --- | --- |
| Elk concept heeft een prefLabel | `sh:minCount 1` op `skos:prefLabel` | Violation |
| Minimaal één Nederlands prefLabel | `sh:qualifiedValueShape` met `sh:languageIn` en `sh:qualifiedMinCount 1` | Violation |
| Maximaal één prefLabel per taal | `sh:uniqueLang true` | Violation |
| Elk concept heeft een definitie | `sh:minCount 1` op `skos:definition` | Warning |
| Concept-URI's volgen het patroon | `sh:pattern` op de IRI | Violation |

Voorbeeld van een patroonregel:

```turtle
ex:UriShape a sh:NodeShape ;
    sh:targetClass skos:Concept ;
    sh:nodeKind sh:IRI ;
    sh:pattern "^https://example.org/ambachten/" ;
    sh:message "Een concept-URI begint met https://example.org/ambachten/."@nl .
```

Heb je meer bestanden in één repository, zoals thesaurus en ontologie? Geef dan elke tag een voorvoegsel: `thesaurus-v0.1.0` en `ontologie-v0.1.0`. Dan blijft duidelijk welke versie bij welk bestand hoort.

## Wat een shape wel en niet controleert

Een controle die groen is, zegt minder dan je denkt. Er zijn drie lagen.

| Laag | Vraag | Wie of wat controleert |
| --- | --- | --- |
| Syntaxis | Is het bestand geldig Turtle? | `syntaxis.py`, `riot --validate` |
| Structuur | Voldoet de data aan de regels van de shape? | SHACL met `pyshacl` |
| Inhoud | Is de definitie juist? Is het concept goed geplaatst? | Een mens, in de pull request |

Een shape kan ook iets anders afdwingen dan je bedoelt. Een voorbeeld uit dit project. Deze regel leek te zeggen "minimaal één Nederlands prefLabel":

```turtle
sh:path skos:prefLabel ;
sh:minCount 1 ;
sh:languageIn ( "nl" ) ;
sh:message "Een concept heeft minimaal één Nederlands prefLabel."@nl ;
```

`sh:languageIn` toetst elke waarde apart. De regel eist dus: alle prefLabels zijn Nederlands. Een concept met `"smid"@nl` en `"smith"@en` faalt, terwijl de melding iets anders belooft.

| Concept heeft | Verwacht | Oude shape |
| --- | --- | --- |
| alleen een Nederlands label | goed | goed |
| een Nederlands en een Engels label | goed | fout |
| alleen een Engels label | fout | fout |

De juiste vorm telt de Nederlandse labels:

```turtle
sh:path skos:prefLabel ;
sh:qualifiedValueShape [ sh:languageIn ( "nl" ) ] ;
sh:qualifiedMinCount 1 ;
```

Nu telt SHACL de waarden die aan `languageIn` voldoen. Er moet minstens één zijn. Een Engels label erbij mag.

Les: test een nieuwe shape met data die moet slagen en met data die moet falen. Controleer ook of de melding klopt met wat de regel doet.

## Oefening

1. Maak de ontologie en de shapes zoals hierboven.
2. Valideer `thesaurus/ambachten.ttl` met `pyshacl`. Je ziet `Conforms: False` met waarschuwingen over definities.
3. Voeg bij `ex:smid` een tweede Nederlandse prefLabel toe, bijvoorbeeld `"ijzersmid"@nl`. Valideer opnieuw en lees de fout.
4. Herstel de fout en vul de definities aan.
5. Maak `.github/workflows/valideer.yml`, push op een branch en open een pull request. Kijk of de controle groen wordt.

6. Voeg bij `ex:smid` een Engels label toe: `skos:prefLabel "smith"@en`. Valideer met de shape uit `examples/erfgoedlab`. Het moet slagen. Zet dan tijdelijk de oude regel (`sh:minCount 1` met `sh:languageIn ( "nl" )`) terug en kijk wat er gebeurt.

Controlevraag: waarom staan de ontologie en de shapes in aparte bestanden?

Antwoord: de ontologie beschrijft de betekenis, de shapes beschrijven wat een dataset moet voldoen. Shapes veranderen vaker en per toepassing. Gescheiden voorkom je dat een aanscherping van een regel het model zelf wijzigt.
