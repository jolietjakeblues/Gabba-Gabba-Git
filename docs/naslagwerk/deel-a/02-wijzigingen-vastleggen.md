# 2 Wijzigingen vastleggen

## Doel

Na dit hoofdstuk leg je wijzigingen in je thesaurus vast in de drie stappen die Git kent. Je leest `git status` goed en schrijft commitberichten die later nog te volgen zijn.

## Uitleg

Een wijziging doorloopt drie plekken. Dat is het verschil tussen Git en een gewone map met kopieën.

| Plek | Wat staat er | Hoe komt een wijziging er |
| --- | --- | --- |
| Werkmap | Je bestanden zoals ze nu zijn | Je bewerkt ze zelf |
| Staging area | De wijzigingen die in de volgende commit komen | `git add` |
| Repository | Alle vastgelegde commits | `git commit` |

Het staging area laat je kiezen. Je hebt drie bestanden aangepast, maar legt er nu twee vast. De rest volgt in een aparte commit met een eigen bericht.

`git status` laat zien waar je bent. Het toont drie lijsten:

- **Changes to be committed**: wat in het staging area staat.
- **Changes not staged for commit**: wijzigingen in bestanden die Git al kent, maar die niet zijn gestaged.
- **Untracked files**: nieuwe bestanden die Git nog niet volgt.

Bestanden zonder wijziging staan er niet in. `git status` toont dus het verschil met de laatste commit, niet alle bestanden.

## Voorbeeldcommando's

De uitvoer komt uit de repository van hoofdstuk 1. Zorg dat `README.md` één regel bevat: `# erfgoedlab`.

### De basisbestanden vastleggen

```
git add .gitignore .gitattributes README.md
git commit -m "Voeg basisbestanden toe"
```

Verwachte uitvoer:

```
[main (root-commit) 1b4f7c2] Voeg basisbestanden toe
 3 files changed, 19 insertions(+)
 create mode 100644 .gitattributes
 create mode 100644 .gitignore
 create mode 100644 README.md
```

De eerste commit heet `root-commit`, want er gaat niets aan vooraf.

### Een thesaurus toevoegen

Vervang de inhoud van `thesaurus/ambachten.ttl` door dit:

```turtle
@prefix ex:   <https://example.org/ambachten/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:schema a skos:ConceptScheme ;
    skos:prefLabel "Ambachten"@nl .

ex:smid a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "smid"@nl ;
    skos:definition "Ambachtsman die metaal smeedt."@nl .
```

```
git status
```

```
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	thesaurus/

nothing added to commit but untracked files present (use "git add" to track)
```

Zet het bestand in het staging area en controleer.

```
git add thesaurus/ambachten.ttl
git status
```

```
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   thesaurus/ambachten.ttl
```

Leg het vast.

```
git commit -m "Voeg concept smid toe"
```

```
[main 3f2a9c1] Voeg concept smid toe
 1 file changed, 10 insertions(+)
 create mode 100644 thesaurus/ambachten.ttl
```

### Een wijziging aanbrengen

Voeg onderaan `thesaurus/ambachten.ttl` een concept toe:

```turtle

ex:wagenmaker a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "wagenmaker"@nl .
```

```
git status
```

```
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   thesaurus/ambachten.ttl

no changes added to commit (use "git add" and/or "git commit -a")
```

```
git add thesaurus/ambachten.ttl
git commit -m "Voeg concept wagenmaker toe"
```

```
[main 8c1d4e0] Voeg concept wagenmaker toe
 1 file changed, 4 insertions(+)
```

### Handige varianten

| Commando | Wat het doet |
| --- | --- |
| `git add .` | Zet alle wijzigingen en nieuwe bestanden in de huidige map in het staging area |
| `git add -p` | Laat je per stukje kiezen wat mee mag |
| `git commit -a -m "bericht"` | Staget en commit wijzigingen in bestanden die Git al volgt. Nieuwe bestanden slaat het over |
| `git restore --staged bestand` | Haalt een bestand uit het staging area. Je werk blijft staan |
| `git commit` zonder `-m` | Opent je teksteditor voor een langer bericht |

## Praktijkvoorbeeld: commitberichten bij data

In een thesaurus wil je later weten wat er is veranderd en waarom. Het bericht is je logboek.

| Liever niet | Beter |
| --- | --- |
| `wijzigingen` | `Voeg concept wagenmaker toe` |
| `fix` | `Corrigeer prefLabel van smid` |
| `update thesaurus` | `Verplaats timmerman onder houtbewerking` |
| `nieuwe versie` | `Verwijder dubbel altLabel bij smid` |

Regels die werken:

- Schrijf wat je hebt veranderd, in de gebiedende wijs of als korte zin.
- Eerste regel maximaal ongeveer 70 tekens.
- Eén logische wijziging per commit. Een nieuw concept en een gecorrigeerde spelling zijn twee commits.
- Scheid opmaak van inhoud. Herformatteer je een bestand? Doe dat in een eigen commit, bijvoorbeeld `Herformatteer ambachten.ttl, geen inhoudelijke wijziging`. Anders verdwijnt de echte wijziging in de ruis.

## Oefening

1. Voeg het concept `ex:timmerman` toe met `skos:prefLabel "timmerman"@nl` en `skos:altLabel "houtbewerker"@nl`.
2. Controleer met `git status` dat het bestand als gewijzigd staat.
3. Zet het in het staging area en commit met een duidelijk bericht.
4. Voer `git log --oneline` uit.

Verwachte uitvoer van stap 4. Jouw hashes zijn anders:

```
a41b7de Voeg concept timmerman toe
8c1d4e0 Voeg concept wagenmaker toe
3f2a9c1 Voeg concept smid toe
1b4f7c2 Voeg basisbestanden toe
```

Controlevraag: je past `README.md` en `ambachten.ttl` aan. Je wilt ze apart vastleggen. Wat doe je?

Antwoord: `git add README.md`, daarna `git commit -m "..."`. Doe dan hetzelfde voor `thesaurus/ambachten.ttl` met een eigen bericht.
