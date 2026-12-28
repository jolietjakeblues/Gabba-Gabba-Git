# 12 Markdown-documentatie

## Doel

Na dit hoofdstuk schrijf je documentatie in Markdown die samen met je data wordt beheerd. Je kent de vaste bestanden in een repository en schrijft tekst waarvan de diff leesbaar blijft.

## Uitleg

Markdown is platte tekst met lichte opmaak. GitHub toont het als een nette pagina. Omdat het tekst is, werkt Git er goed mee: je ziet per wijziging wat er in de uitleg is veranderd en kunt hem laten reviewen zoals data.

Een repository heeft een paar vaste documenten:

| Bestand | Beantwoordt de vraag | Wie leest het |
| --- | --- | --- |
| `README.md` | Wat is dit en hoe begin ik? | Iedereen die de repository opent |
| `CHANGELOG.md` | Wat is er per versie veranderd? | Gebruikers van je data |
| `CONTRIBUTING.md` | Hoe draag ik bij? | Collega's en externe bijdragers |
| `docs/besluiten/` | Waarom is dit zo gekozen? | Beheerders, nu en later |
| `LICENSE` | Wat mag ik met de data? | Hergebruikers |
| `CITATION.cff` | Hoe verwijs ik ernaar? | Onderzoekers en publicaties |

GitHub toont `README.md` automatisch onder de bestandenlijst van de repository.

## Voorbeeldcommando's

### Een README

Maak `README.md`:

````markdown
# erfgoedlab

Fictieve voorbeeldrepository met een thesaurus over ambachten,
een dataset, een ontologie, shapes, queries en een ETL-script.

## Inhoud

| Map | Inhoud |
| --- | --- |
| `thesaurus/` | SKOS-thesaurus in Turtle |
| `data/` | Dataset in TriG |
| `ontologie/` | OWL-ontologie |
| `shapes/` | SHACL-shapes |
| `queries/` | SPARQL-queries |
| `docs/` | Specificatie |

## Aan de slag

```
git clone https://github.com/organisatie/erfgoedlab.git
cd erfgoedlab
pyshacl -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).

## Licentie

De data valt onder CC0 1.0. Kies bewust een licentie en zet die in `LICENSE`.
````

### Een changelog

Houd een changelog bij voor mensen die je data gebruiken. Schrijf wat er voor hen verandert, niet elke commit. Een bekende opzet is Keep a Changelog.

Maak `CHANGELOG.md`:

```markdown
# Changelog

Alle belangrijke wijzigingen staan in dit bestand.

## [Niet gepubliceerd]

## [0.1.0] - 2026-12-20

### Toegevoegd
- Concepten smid, wagenmaker, timmerman, schilder, glazenier en metaalbewerker.
- Overkoepelend concept houtbewerking.

### Gewijzigd
- Definitie van smid aangescherpt.

### Afgeraden
- Concept smeder. Gebruik smid.
```

Bij elke pull request zet je de wijziging onder `[Niet gepubliceerd]`. Bij een release hernoem je die kop naar het versienummer met datum.

### Een besluit vastleggen

In hoofdstuk 7 bleef de vraag open of je `skos:broader` of ook `skos:narrower` vastlegt. Schrijf zo'n keuze op, dan hoef je haar niet opnieuw te bespreken.

Maak `docs/besluiten/0001-alleen-skos-broader.md`:

```markdown
# 0001 Alleen skos:broader vastleggen

Status: aangenomen
Datum: 2026-12-13

## Context
In de thesaurus kunnen we relaties op twee manieren vastleggen.
We kunnen `skos:broader` en `skos:narrower` allebei opnemen,
of alleen `skos:broader`.

## Besluit
We leggen alleen `skos:broader` vast.
De omgekeerde relatie leiden we af bij gebruik.

## Gevolgen
- Elke relatie staat op één plek. Dat voorkomt tegenstrijdigheden.
- Gebruikers die `skos:narrower` verwachten, moeten die afleiden.
```

Het bestandsnummer houdt de volgorde vast. Een besluit pas je niet aan. Verandert de keuze, schrijf dan een nieuw besluit dat het oude vervangt en zet bij het oude de status `vervangen door 0005`.

### Wat GitHub extra weergeeft

| Onderdeel | Hoe schrijf je het |
| --- | --- |
| Tabel | Met `\|` en een regel met `---` |
| Takenlijst | `- [ ] taak` en `- [x] gedaan` |
| Diagram | Een codeblok met de taal `mermaid` |
| Aandachtsblok | `> [!NOTE]` op de eerste regel van een citaat |
| Link naar een regel | `https://github.com/organisatie/erfgoedlab/blob/main/thesaurus/ambachten.ttl#L10` |

Een diagram met Mermaid:

````markdown
```mermaid
flowchart LR
    A[Werkmap] -->|git add| B[Staging area]
    B -->|git commit| C[Lokale repo]
    C -->|git push| D[GitHub]
```
````

Op GitHub zie je hiervan een diagram. In je bewerker zie je de bron.

### Leesbare diffs van tekst

Git vergelijkt per regel. Een alinea van tien zinnen op één regel is bij elke aanpassing helemaal gewijzigd. Schrijf daarom **één zin per regel**. Markdown toont ze toch als een doorlopende alinea.

```
-De thesaurus bevat ambachten. Hij wordt beheerd door team Thesauri.
+De thesaurus bevat ambachten en beroepen.
+Hij wordt beheerd door team Thesauri.
```

Bekijk de wijziging per woord:

```
git diff --word-diff
```

Wil je opmaakfouten vinden, zoals een overgeslagen kopniveau? Gebruik dan optioneel een controle als `markdownlint`:

```
npx markdownlint-cli2 "**/*.md"
```

## Praktijkvoorbeeld: documentatie hoort bij de wijziging

Documentatie die los van de data wordt bijgewerkt, loopt achter. Behandel het als onderdeel van dezelfde wijziging.

- Elke pull request die iets verandert voor gebruikers, past `CHANGELOG.md` aan.
- Elke keuze met gevolgen krijgt een besluit in `docs/besluiten/`.
- Zet "Documentatie bijgewerkt" op de checklist van je pull request-sjabloon (hoofdstuk 13).
- Verwijs in de pull request naar het issue en het besluit.

## Oefening

1. Schrijf `README.md` met een tabel van je mappen.
2. Maak `CHANGELOG.md` met een kop `[Niet gepubliceerd]` en `[0.1.0]`.
3. Schrijf besluit `0001` over `skos:broader`.
4. Voeg aan `README.md` een Mermaid-diagram toe.
5. Commit op een branch, push en open een pull request. Bekijk op GitHub hoe het er uitziet.

Verwacht resultaat: onder de bestandenlijst toont GitHub je README met tabel en diagram. In de pull request is de diff per zin leesbaar.

Controlevraag: waarom schrijf je één zin per regel?

Antwoord: Git vergelijkt per regel. Bij één zin per regel toont een diff alleen de zin die is aangepast. Bij een lange regel toont hij de hele alinea als gewijzigd.
