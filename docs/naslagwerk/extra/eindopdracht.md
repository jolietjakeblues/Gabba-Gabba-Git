# Eindopdracht: van wijziging tot release

Je doorloopt de hele keten: een concept toevoegen, een controle laten falen, repareren, laten reviewen en publiceren. Je gebruikt de sjabloonrepository `erfgoedlab`.

## Wat je nodig hebt

- Git, Python en `pip install rdflib pyshacl`.
- Een eigen kopie van het sjabloon [erfgoedlab](https://github.com/jolietjakeblues/erfgoedlab). Kies op GitHub "Use this template", Create a new repository.
- Een tweede persoon voor de review, of een eigen tweede account.

## Stap 1: maak een branch

```
git switch -c voeg-kuiper-toe
```

## Stap 2: voeg een concept toe, met een fout

Zet dit onderaan `thesaurus/ambachten.ttl`. Het label is Engels.

```turtle

ex:kuiper a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "cooper"@en .
```

## Stap 3: laat de controles draaien

```
python controle/syntaxis.py
pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

De syntaxiscontrole slaagt: het bestand is geldig Turtle. De SHACL-controle faalt:

```
Validation Report
Conforms: False
Results (3):
...
	Severity: sh:Violation
	Focus Node: ex:kuiper
	Result Path: skos:prefLabel
	Message: Een concept heeft minimaal één Nederlands prefLabel.
```

Dit is de kern van de oefening. Geldige syntaxis is niet hetzelfde als een goed concept. De uitvoer bevat ook twee waarschuwingen over ontbrekende definities. Die laten `Conforms` niet falen.

## Stap 4: repareer

Vervang het label en voeg een definitie toe:

```turtle

ex:kuiper a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "kuiper"@nl ;
    skos:definition "Ambachtsman die vaten en tonnen maakt."@nl .
```

Draai de controle opnieuw. Je ziet nu:

```
Validation Report
Conforms: True
```

## Stap 5: bekijk wat je wijzigde

```
python controle/rdf-diff.py <(git show main:thesaurus/ambachten.ttl) thesaurus/ambachten.ttl
```

Werkt dat niet in jouw shell? Sla de oude versie eerst op:

```
git show main:thesaurus/ambachten.ttl > oud.ttl
python controle/rdf-diff.py oud.ttl thesaurus/ambachten.ttl
```

Verwachte uitvoer:

```
+ ex:kuiper rdf:type skos:Concept
+ ex:kuiper skos:definition "Ambachtsman die vaten en tonnen maakt."@nl
+ ex:kuiper skos:inScheme ex:schema
+ ex:kuiper skos:prefLabel "kuiper"@nl

0 verwijderd, 4 toegevoegd, 24 ongewijzigd.
```

Gooi `oud.ttl` daarna weg. Leg het bestand niet vast.

## Stap 6: leg vast en open een pull request

```
git add thesaurus/ambachten.ttl
git commit -m "Voeg concept kuiper toe"
git push -u origin voeg-kuiper-toe
gh pr create --title "Voeg concept kuiper toe" --body "Nieuw ambacht. De SHACL-controle slaagt."
```

## Stap 7: review

De tweede persoon controleert in de pull request:

- Klopt de definitie inhoudelijk?
- Staat het concept onder het juiste bovenliggende concept?
- Is de controle groen?

Geen goedkeuring zonder antwoord op deze drie vragen.

## Stap 8: samenvoegen en publiceren

Voeg eerst de pull request samen, nadat de reviewer akkoord is en de controle groen is:

```
gh pr merge --squash --delete-branch
```

Je kunt ook de knop "Squash and merge" op GitHub gebruiken. Haal daarna de nieuwe `main` op en maak de release:

```
git switch main
git pull
git tag -a v0.2.0 -m "Voeg kuiper toe"
git push origin v0.2.0
gh release create v0.2.0 --generate-notes
```

## Controlelijst

- [ ] De controle faalde bij stap 3 en slaagde bij stap 4.
- [ ] De diff in stap 5 toont precies vier toegevoegde triples.
- [ ] De pull request is gereviewd door iemand anders.
- [ ] De pull request is samengevoegd.
- [ ] De release `v0.2.0` bestaat.

## Verdieping

Doe de opdracht opnieuw met een conflict: laat een collega tegelijk dezelfde definitie wijzigen. Gebruik de [oefening over een mergeconflict](../oefeningen/mergeconflict-in-turtle.md).
