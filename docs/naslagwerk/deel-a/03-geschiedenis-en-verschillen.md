# 3 Geschiedenis en verschillen

## Doel

Na dit hoofdstuk beantwoord je vragen als: wat is er gewijzigd, wanneer, door wie en waarom? Je gebruikt daarvoor `git log`, `git show`, `git diff` en `git blame`.

## Uitleg

Elke commit heeft een hash. Met die hash verwijs je naar een commit. De eerste 7 tekens zijn meestal genoeg.

`HEAD` is de commit waar je nu op staat. `HEAD~1` is de commit ervoor.

| Vraag | Commando |
| --- | --- |
| Welke commits zijn er? | `git log` of `git log --oneline` |
| Wat zat er in één commit? | `git show hash` |
| Wat heb ik nog niet vastgelegd? | `git diff` |
| Wat staat klaar voor de volgende commit? | `git diff --staged` |
| Wat is er verschillend tussen twee commits of branches? | `git diff a b` |
| Wie schreef deze regel? | `git blame bestand` |
| Wanneer kwam of verdween deze tekst? | `git log -S"tekst"` |

## Voorbeeldcommando's

De uitvoer hoort bij de repository na de oefening van hoofdstuk 2.

### De geschiedenis bekijken

```
git log
```

```
commit a41b7de9c3e5f0b2d1a8e47c6f9b0d3a5e2c1f87
Author: Voornaam Achternaam <voornaam@example.org>
Date:   Sun Dec 13 14:20:11 2026 +0100

    Voeg concept timmerman toe

commit 8c1d4e0...
```

Kort overzicht, één regel per commit:

```
git log --oneline
```

```
a41b7de Voeg concept timmerman toe
8c1d4e0 Voeg concept wagenmaker toe
3f2a9c1 Voeg concept smid toe
1b4f7c2 Voeg basisbestanden toe
```

### Zoeken in de geschiedenis

```
git log --oneline -- thesaurus/ambachten.ttl
git log --author="Achternaam" --oneline
git log --since="2026-12-01" --oneline
git log -S"wagenmaker" --oneline
```

De laatste vraagt: in welke commit kwam het woord `wagenmaker` erbij of ging het weg?

```
8c1d4e0 Voeg concept wagenmaker toe
```

### Eén commit bekijken

```
git show 8c1d4e0
```

```
commit 8c1d4e0...
Author: Voornaam Achternaam <voornaam@example.org>
Date:   Sun Dec 13 14:12:40 2026 +0100

    Voeg concept wagenmaker toe

diff --git a/thesaurus/ambachten.ttl b/thesaurus/ambachten.ttl
index 5d1e3a2..b7c9f04 100644
--- a/thesaurus/ambachten.ttl
+++ b/thesaurus/ambachten.ttl
@@ -8,3 +8,7 @@ ex:smid a skos:Concept ;
     skos:inScheme ex:schema ;
     skos:prefLabel "smid"@nl ;
     skos:definition "Ambachtsman die metaal smeedt."@nl .
+
+ex:wagenmaker a skos:Concept ;
+    skos:inScheme ex:schema ;
+    skos:prefLabel "wagenmaker"@nl .
```

Zo lees je een diff:

- Een regel met `+` is toegevoegd. Een regel met `-` is verwijderd.
- Regels zonder teken zijn context.
- `@@ -8,3 +8,7 @@` zegt: in de oude versie vanaf regel 8, 3 regels. In de nieuwe versie vanaf regel 8, 7 regels.
- De hashes achter `index` verschillen bij jou.

### Verschillen vóór je commit

Pas de definitie van `smid` aan naar `Ambachtsman die metaal smeedt, meestal ijzer.` en kijk wat Git ziet.

```
git diff
```

```
diff --git a/thesaurus/ambachten.ttl b/thesaurus/ambachten.ttl
index b7c9f04..e41a8d3 100644
--- a/thesaurus/ambachten.ttl
+++ b/thesaurus/ambachten.ttl
@@ -7,7 +7,7 @@ ex:schema a skos:ConceptScheme ;
 ex:smid a skos:Concept ;
     skos:inScheme ex:schema ;
     skos:prefLabel "smid"@nl ;
-    skos:definition "Ambachtsman die metaal smeedt."@nl .
+    skos:definition "Ambachtsman die metaal smeedt, meestal ijzer."@nl .
 
 ex:wagenmaker a skos:Concept ;
     skos:inScheme ex:schema ;
```

Zet de wijziging in het staging area. `git diff` is nu leeg. De wijziging zie je met `--staged`.

```
git add thesaurus/ambachten.ttl
git diff
git diff --staged
```

De eerste uitvoer is leeg. De tweede toont dezelfde diff als hierboven.

Wil je per woord vergelijken in plaats van per regel?

```
git diff --staged --word-diff
```

```
    skos:definition "Ambachtsman die metaal [-smeedt."@nl-]{+smeedt, meestal ijzer."@nl+} .
```

Leg vast en bekijk de samenvatting:

```
git commit -m "Verbeter definitie smid"
git log --stat -1
```

```
commit e5a7c31...
Author: Voornaam Achternaam <voornaam@example.org>
Date:   Sun Dec 13 15:02:09 2026 +0100

    Verbeter definitie smid

 thesaurus/ambachten.ttl | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### Wie schreef deze regel?

```
git blame -L 7,10 thesaurus/ambachten.ttl
```

```
3f2a9c1a (Voornaam Achternaam 2026-12-13 14:05:41 +0100  7) ex:smid a skos:Concept ;
3f2a9c1a (Voornaam Achternaam 2026-12-13 14:05:41 +0100  8)     skos:inScheme ex:schema ;
3f2a9c1a (Voornaam Achternaam 2026-12-13 14:05:41 +0100  9)     skos:prefLabel "smid"@nl ;
e5a7c31d (Voornaam Achternaam 2026-12-13 15:02:09 +0100 10)     skos:definition "Ambachtsman die metaal smeedt, meestal ijzer."@nl .
```

Per regel zie je de commit, de auteur en het tijdstip. Daarmee vind je ook het commitbericht en dus de reden.

## Praktijkvoorbeeld: schone diffs van RDF

Een diff is alleen bruikbaar als er alleen verandert wat inhoudelijk is gewijzigd. Bij RDF gaat dat soms mis.

- Een tool schrijft dezelfde triples in een andere volgorde.
- Een export maakt andere namen voor blank nodes.
- Een editor wijzigt inspringing of regeleinden.

Drie afspraken helpen:

1. Schrijf bestanden altijd met dezelfde tool en instellingen weg.
2. Commit herformattering apart van inhoud (hoofdstuk 2).
3. Wil je de betekenis vergelijken in plaats van de tekst? Zet beide versies om naar gesorteerde N-Triples.

```
git show HEAD~1:thesaurus/ambachten.ttl > vorige.ttl
riot --output=ntriples vorige.ttl | sort > vorige.nt
riot --output=ntriples thesaurus/ambachten.ttl | sort > nu.nt
diff vorige.nt nu.nt
```

`riot` hoort bij de Apache Jena-opdrachtregeltools. De `diff` toont alleen de wijziging in betekenis, per triple:

```
< <https://example.org/ambachten/smid> <http://www.w3.org/2004/02/skos/core#definition> "Ambachtsman die metaal smeedt."@nl .
---
> <https://example.org/ambachten/smid> <http://www.w3.org/2004/02/skos/core#definition> "Ambachtsman die metaal smeedt, meestal ijzer."@nl .
```

Let op: dit werkt niet bij blank nodes. Hun namen verschillen per keer. Geef belangrijke resources daarom een eigen URI.

## Oefening

1. Pas de definitie van `smid` aan zoals hierboven. Bekijk `git diff`.
2. Zet de wijziging in het staging area en bekijk `git diff --staged`.
3. Commit met bericht `Verbeter definitie smid`.
4. Zoek met `git log -S"ijzer" --oneline` wanneer het woord `ijzer` erbij kwam.
5. Bekijk met `git blame -L 7,10 thesaurus/ambachten.ttl` wie regel 10 schreef.

Verwachte uitvoer van stap 4:

```
e5a7c31 Verbeter definitie smid
```

Controlevraag: je wilt weten wanneer het label `wagenmaker` is toegevoegd en door wie. Welk commando gebruik je?

Antwoord: `git log -S"wagenmaker" --format="%h %an %ad %s"`. Je ziet hash, auteur, datum en bericht op één regel.
