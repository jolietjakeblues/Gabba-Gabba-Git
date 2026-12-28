# 1 Repository inrichten

## Doel

Na dit hoofdstuk heb je een repository met een vaste mapstructuur voor je linked data. Je weet wat Git wel en niet bijhoudt.

## Uitleg

Een repository is een gewone map met een verborgen map `.git`. Daarin bewaart Git de volledige geschiedenis. Verwijder je `.git`, dan houd je een gewone map met bestanden over.

Git volgt bestanden, geen lege mappen. Een map bestaat voor Git pas als er een bestand in staat.

Je regelt drie dingen voordat je begint:

- Wie je bent. Je naam en e-mailadres staan in elke commit.
- Hoe de standaardbranch heet. In dit naslagwerk is dat `main`.
- Wat Git moet negeren en hoe regeleinden werken. Dat staat in `.gitignore` en `.gitattributes`.

## Voorbeeldcommando's

### Git instellen

Dit doe je één keer per computer.

```
git config --global user.name "Voornaam Achternaam"
git config --global user.email "voornaam@example.org"
git config --global init.defaultBranch main
git config --global --list
```

Verwachte uitvoer van de laatste regel. Je ziet ook andere instellingen als je die hebt.

```
user.name=Voornaam Achternaam
user.email=voornaam@example.org
init.defaultBranch=main
```

### Een nieuwe repository maken

```
mkdir erfgoedlab
cd erfgoedlab
git init
```

Verwachte uitvoer:

```
Initialized empty Git repository in /home/jij/erfgoedlab/.git/
```

### Een bestaande repository ophalen

```
git clone https://github.com/organisatie/erfgoedlab.git
```

Verwachte uitvoer. De aantallen verschillen per repository.

```
Cloning into 'erfgoedlab'...
remote: Enumerating objects: 42, done.
remote: Counting objects: 100% (42/42), done.
remote: Compressing objects: 100% (30/30), done.
remote: Total 42 (delta 8), reused 40 (delta 6), pack-reused 0
Receiving objects: 100% (42/42), 12.40 KiB | 4.13 MiB/s, done.
Resolving deltas: 100% (8/8), done.
```

Een `clone` haalt de volledige geschiedenis op, stelt de remote `origin` in en zet de standaardbranch klaar.

## Praktijkvoorbeeld: een mapstructuur voor linked data

Geef elk soort bestand een eigen map. Dan zie je in een pull request direct wat er verandert.

| Map | Bevat | Waarom apart |
| --- | --- | --- |
| `thesaurus/` | SKOS-thesauri in Turtle | Andere reviewers dan bij modellen |
| `data/` | Datasets in TriG of N-Quads | Grote bestanden, eigen controles |
| `ontologie/` | OWL-ontologieën | Wijzigingen raken veel andere bestanden |
| `shapes/` | SHACL-shapes | Regels naast het model, niet erin |
| `queries/` | SPARQL-queries (`.rq`) | Elke query is een eigen bestand |
| `etl/` en `bronnen/` | Scripts en brongegevens | Herhaalbare omzetting |
| `docs/` | Documentatie en specificaties | Eigen publicatie via GitHub Pages |

Kies bestandsnamen in kleine letters, zonder spaties en zonder versienummer. Dus `ambachten.ttl`, niet `Ambachten v2 definitief.ttl`. De versies houdt Git zelf bij.

### .gitignore

Dit bestand zegt wat Git moet overslaan.

```
# Tijdelijke bestanden
*.tmp
*.log
.DS_Store

# Python
__pycache__/
.venv/

# Tussenresultaten van ETL
etl/uitvoer/

# Geheimen
.env
```

### .gitattributes

Dit bestand zorgt dat regeleinden op elke computer gelijk zijn. Anders toont Git bij Windows- en Mac-gebruikers verschillen in regels die niemand heeft aangepast.

```
*.ttl  text eol=lf
*.trig text eol=lf
*.rq   text eol=lf
*.md   text eol=lf
```

### Grote bestanden

GitHub waarschuwt bij bestanden groter dan 50 MiB en weigert bestanden groter dan 100 MiB. Een volledige datadump hoort daarom niet in de repository. Zet zo'n dump bij een release (hoofdstuk 13) of gebruik Git LFS.

Tip: zet je repository niet in een map die OneDrive of Dropbox synchroniseert. De synchronisatie kan de verborgen map `.git` beschadigen.

## Oefening

1. Stel Git in met je eigen naam en e-mailadres.
2. Maak de map `erfgoedlab` en voer `git init` uit.
3. Maak de mappen uit de tabel hierboven.
4. Maak `README.md`, `.gitignore` en `.gitattributes` met de inhoud uit dit hoofdstuk.
5. Maak een bestand `thesaurus/ambachten.ttl` met één regel: `# Thesaurus Ambachten`.
6. Voer `git status` uit.

Verwachte uitvoer van stap 6:

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitattributes
	.gitignore
	README.md
	thesaurus/

nothing added to commit but untracked files present (use "git add" to track)
```

De map `queries/` is leeg. Daarom staat ze niet in de uitvoer. Zodra je er een bestand in zet, verschijnt ze.

Controlevraag: waarom staat `thesaurus/` er wel in en `queries/` niet?

Antwoord: in `thesaurus/` staat een bestand. `queries/` is leeg en Git volgt geen lege mappen.
