# 4 Branches en merges

## Doel

Na dit hoofdstuk werk je aan een wijziging zonder de hoofdlijn te verstoren. Je voegt de wijziging samen en lost een mergeconflict op in een Turtle-bestand.

## Uitleg

Een branch is een eigen lijn van commits. De hoofdlijn heet `main`. Je maakt een branch voor elke wijziging, werkt daar, en voegt hem samen als het klaar is.

Maken en wisselen doe je met `git switch`. Samenvoegen doe je met `git merge`. Je merget altijd vanaf de branch die de wijzigingen ontvangt.

Er zijn twee soorten merges:

- **Fast-forward**: `main` is niet verder gegaan sinds je branch maakte. Git schuift `main` gewoon op.
- **Merge commit**: beide lijnen zijn verder gegaan. Git maakt een nieuwe commit die ze samenbrengt.

Soms kan Git de lijnen niet zelf combineren. Dan krijg je een **conflict**. Jij beslist dan wat er in het bestand komt.

| Commando | Wat het doet |
| --- | --- |
| `git branch` | Toont alle lokale branches. De huidige heeft een `*` |
| `git switch -c naam` | Maakt een branch en schakelt erheen |
| `git switch naam` | Schakelt naar een bestaande branch |
| `git merge naam` | Voegt die branch samen met je huidige branch |
| `git merge --abort` | Breekt een merge met conflict af |
| `git branch -d naam` | Verwijdert een samengevoegde branch |
| `git log --oneline --graph` | Toont de lijnen van commits als boom |

## Voorbeeldcommando's

### Een branch maken

```
git switch -c voeg-schilder-toe
```

```
Switched to a new branch 'voeg-schilder-toe'
```

Voeg onderaan `thesaurus/ambachten.ttl` een concept toe en commit:

```turtle

ex:schilder a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "schilder"@nl ;
    skos:definition "Persoon die oppervlakken beschildert."@nl .
```

```
git add thesaurus/ambachten.ttl
git commit -m "Voeg concept schilder toe"
git branch
```

```
[voeg-schilder-toe d92e5b3] Voeg concept schilder toe
 1 file changed, 5 insertions(+)
  main
* voeg-schilder-toe
```

### Samenvoegen met fast-forward

```
git switch main
git merge voeg-schilder-toe
```

```
Switched to branch 'main'
Updating e5a7c31..d92e5b3
Fast-forward
 thesaurus/ambachten.ttl | 5 +++++
 1 file changed, 5 insertions(+)
```

Ruim de branch op:

```
git branch -d voeg-schilder-toe
```

```
Deleted branch voeg-schilder-toe (was d92e5b3).
```

Verwijdert `-d` niet en zegt Git `not fully merged`? Dan zit er werk in de branch dat nog nergens anders staat. Kijk eerst wat het is. Pas als je zeker weet dat je het kwijt wilt, gebruik je `-D`.

### Een conflict veroorzaken en oplossen

Twee collega's voegen tegelijk een concept toe onderaan hetzelfde bestand. Dat is in een thesaurus een van de meest voorkomende conflicten.

```
git switch -c voeg-glazenier-toe
# voeg ex:glazenier onderaan toe, dan:
git commit -am "Voeg concept glazenier toe"

git switch main
git switch -c voeg-metaalbewerker-toe
# voeg ex:metaalbewerker onderaan toe, dan:
git commit -am "Voeg concept metaalbewerker toe"

git switch main
git merge voeg-glazenier-toe
git merge voeg-metaalbewerker-toe
```

De eerste merge is een fast-forward. De tweede geeft een conflict:

```
Auto-merging thesaurus/ambachten.ttl
CONFLICT (content): Merge conflict in thesaurus/ambachten.ttl
Automatic merge failed; fix conflicts and then commit the result.
```

```
git status
```

```
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   thesaurus/ambachten.ttl

no changes added to commit (use "git add" and/or "git commit -a")
```

Open het bestand. Git heeft markeringen gezet:

```
<<<<<<< HEAD
ex:glazenier a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "glazenier"@nl .
=======
ex:metaalbewerker a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "metaalbewerker"@nl .
>>>>>>> voeg-metaalbewerker-toe
```

De helft boven `=======` is jouw versie (`HEAD`, dus `main`). De helft eronder komt uit de andere branch. Hier wil je beide concepten houden. Verwijder de drie markeringsregels en zet een lege regel tussen de concepten:

```turtle
ex:glazenier a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "glazenier"@nl .

ex:metaalbewerker a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "metaalbewerker"@nl .
```

Controleer dat het bestand nog geldige Turtle is. Een achtergebleven `<<<<<<<` maakt het ongeldig.

```
riot --validate thesaurus/ambachten.ttl
```

Geen uitvoer betekent: geldig. Rond af:

```
git add thesaurus/ambachten.ttl
git commit --no-edit
```

```
[main 7c3e9a1] Merge branch 'voeg-metaalbewerker-toe'
```

Wil je liever stoppen en opnieuw beginnen? Gebruik `git merge --abort`. Je staat dan weer waar je was vóór de merge.

### Het resultaat bekijken

```
git log --oneline --graph
```

```
*   7c3e9a1 (HEAD -> main) Merge branch 'voeg-metaalbewerker-toe'
|\
| * 5e2f8b4 (voeg-metaalbewerker-toe) Voeg concept metaalbewerker toe
* | 0d6a9c7 (voeg-glazenier-toe) Voeg concept glazenier toe
|/
* d92e5b3 Voeg concept schilder toe
* e5a7c31 Verbeter definitie smid
```

## Praktijkvoorbeeld: branches voor data

Een branch per inhoudelijke wijziging houdt reviews klein. Je reviewer ziet één onderwerp en keurt het goed of af.

| Wijziging | Branchnaam |
| --- | --- |
| Nieuw concept | `voeg-schilder-toe` |
| Correctie | `corrigeer-label-smid` |
| Query aanpassen | `query-concepten-zonder-definitie` |
| Shape aanscherpen | `shape-preflabel-verplicht` |
| Issue 12 oplossen | `issue-12-dubbele-labels` |

Afspraken die conflicten klein houden:

- Houd branches kort. Hoe langer een branch leeft, hoe meer `main` verandert.
- Haal vaak `main` binnen met `git merge main` op je branch.
- Wijzig niet in dezelfde commit opmaak en inhoud.
- Beheer je een grote thesaurus met meerdere mensen tegelijk? Overweeg dan één bestand per deelgebied. Parallelle toevoegingen botsen dan minder.

## Oefening

1. Voer het scenario met `voeg-schilder-toe` uit tot en met `git branch -d`.
2. Veroorzaak het conflict met `glazenier` en `metaalbewerker`.
3. Los het op en houd beide concepten.
4. Controleer met `riot --validate`, rond af met `git commit --no-edit`.
5. Bekijk het resultaat met `git log --oneline --graph`.

Controlevraag: waarom geeft Git een conflict, terwijl de twee concepten niets met elkaar te maken hebben?

Antwoord: beide branches hebben tekst toegevoegd op dezelfde plek, onderaan het bestand. Git weet niet in welke volgorde. Dat kiest een mens.

Bonus: veroorzaak een conflict op een regel die beide branches wijzigen, bijvoorbeeld de definitie van `smid`. Bekijk hoe de markeringen er dan uitzien en los het op door één van de twee te kiezen.

Wil je een conflict echt oefenen? Doe de [oefening over een mergeconflict in Turtle](../oefeningen/mergeconflict-in-turtle.md).
