# Naslagwerk: Git en GitHub voor data- en informatiemanagers


Git en GitHub geven je versiebeheer, samenwerking, kwaliteitscontrole en verantwoording voor linked data. Dit naslagwerk laat dat zien met SPARQL-queries, SKOS-thesauri, RDF in Turtle en TriG, ontologieën met SHACL-validatie, ReSpec-documentatie, ETL-scripts en Markdown.

## Voor wie en hoe je het gebruikt

Dit is geen handleiding voor softwareontwikkelaars. Je beheert thesauri, datasets, ontologieën en documentatie. Dit naslagwerk laat zien hoe Git en GitHub daarbij helpen.

- Elk hoofdstuk heeft dezelfde opbouw: doel, uitleg, voorbeeldcommando's met verwachte uitvoer, een praktijkvoorbeeld en een oefening.
- Alle voorbeelden gebruiken fictieve erfgoeddata uit de repository `erfgoedlab`.
- Wil je Git leren? Werk Deel A door en doe de oefeningen.
- Wil je Git toepassen op je eigen linked data? Ga naar het hoofdstuk in Deel B dat bij je werk past.
- Dit naslagwerk wordt zelf beheerd met Git en gepubliceerd met GitHub Pages. Hoofdstuk 14 laat zien hoe.

De uitvoer in dit naslagwerk komt van een Engelstalige Git-installatie. Hashes, tijden en bestandsgroottes zijn bij jou anders.

## De voorbeeldrepository erfgoedlab

In elk hoofdstuk bouw je verder aan dezelfde fictieve repository. Hij bevat een thesaurus over ambachten, een dataset, een ontologie, shapes, queries, een ETL-script en documentatie.

```
erfgoedlab/
├── README.md
├── CHANGELOG.md
├── CITATION.cff
├── .gitignore
├── .gitattributes
├── .githooks/pre-commit
├── .github/
│   ├── CODEOWNERS
│   ├── pull_request_template.md
│   └── workflows/
│       ├── valideer.yml
│       └── etl.yml
├── bronnen/ambachten.csv
├── data/objecten.trig
├── docs/index.html
├── etl/csv_naar_ttl.py
├── ontologie/ambacht-ontologie.ttl
├── queries/concepten-zonder-definitie.rq
├── shapes/concept-shape.ttl
├── tests/verwacht/
└── thesaurus/ambachten.ttl
```

| Map | Inhoud | Hoofdstuk |
| --- | --- | --- |
| `thesaurus/` | SKOS-thesaurus in Turtle | 7 |
| `data/` | Dataset met named graphs in TriG | 8 |
| `ontologie/` en `shapes/` | OWL-ontologie en SHACL-shapes | 9 |
| `queries/` | SPARQL-queries | 6 |
| `docs/` | ReSpec-specificatie | 10 |
| `etl/` en `bronnen/` | Script en brongegevens | 11 |
| `.github/` | Controles, eigenaren en sjablonen | 13 |

## Git en GitHub: het verschil

Git is het programma dat wijzigingen in je bestanden bijhoudt. GitHub is de website waar je Git-repositories deelt en samen aan werkt. Je kunt Git zonder GitHub gebruiken. Andersom niet.

Git is gedistribueerd. Elke ontwikkelaar heeft een volledige kopie van het project, inclusief de hele geschiedenis. Je werkt dus lokaal en deelt later met de remote.

Git helpt je om:

- wijzigingen in bestanden bij te houden
- de geschiedenis van een project te beheren
- samen te werken met anderen
- wijzigingen te vergelijken
- eerdere versies terug te halen

| Onderdeel | Git | GitHub |
| --- | --- | --- |
| Wat is het | Versiebeheersysteem | Platform voor remote repositories |
| Waar draait het | Op jouw computer | Op servers op internet |
| Wat doe je ermee | Commits, branches, merges | Pull requests, issues, reviews |
| Alternatieven | Geen | GitLab, Bitbucket |

```mermaid
flowchart LR
    W["Werkmap<br/>je bestanden"] -->|git add| S["Staging area<br/>wat mee mag"]
    S -->|git commit| L["Lokale repo<br/>commits op je pc"]
    L -->|git push| G["GitHub<br/>gedeelde remote"]
    G -->|git fetch| L
    G -->|"git pull (fetch + merge)"| W
```

Met `git add` en `git commit` gaan wijzigingen naar je lokale repository. Met `git push` deel je ze op GitHub. `git fetch` haalt alleen op. `git pull` haalt op en voegt direct samen met je werkmap.

## Wat de prent anders zegt dan Git

Dit naslagwerk gebruikt de Git-workflowprent als basis. Een paar onderdelen op de prent zijn te kort door de bocht. Dit is wat Git doet.

| Op de prent | Wat klopt |
| --- | --- |
| `git status` toont ook "committed files" | Het toont gestagede, niet-gestagede en nieuwe bestanden ten opzichte van de laatste commit. Bestanden zonder wijziging staan er niet in. |
| Pijl van werkmap naar commit-geschiedenis | Wijzigingen gaan via het staging area. Met `git commit -a` sla je dat over, maar alleen voor bestanden die Git al volgt. |
| `git diff` vergelijkt versies, commits of branches | Zonder opties vergelijkt `git diff` je werkmap met het staging area. `git diff --staged` vergelijkt het staging area met de laatste commit. `git diff a b` vergelijkt twee commits of branches. |
| `git push` uploadt commits | Klopt. De eerste keer geef je `-u origin branch` mee. Dan weet Git welke remote branch bij jouw branch hoort. |
| `git pull` is `fetch` plus `merge` | Klopt standaard. Met `git config pull.rebase true` wordt het `fetch` plus `rebase`. |
| `git branch naam` of `git checkout -b naam` | `git branch naam` maakt alleen een branch. Voor maken en wisselen gebruik je `git switch -c naam`. `git checkout -b` doet hetzelfde, maar is de oudere schrijfwijze. |
| `git branch -d` verwijdert een branch | Het weigert als de branch niet is samengevoegd. `git branch -D` forceert het en kan werk kwijtraken. |
| Een commit krijgt een uniek SHA-ID | Een commit krijgt een hash, standaard SHA-1 van 40 tekens. Je werkt meestal met de eerste 7. |
| `git clone` kopieert een repository | Het kopieert ook de volledige geschiedenis, stelt `origin` in en haalt de standaardbranch uit. |

## Meer

- [Kies je route](extra/kies-je-route.md)
- [Git met knoppen](extra/git-met-knoppen.md)
- [Ik heb iets verkeerd gedaan, wat nu?](extra/wat-nu.md)
- [Veelgemaakte fouten](extra/veelgemaakte-fouten.md)
- [Van repo tot PR: jargon en afkortingen](extra/jargon.md)
- [Grote bestanden en dumps](extra/grote-bestanden.md)
- [Vertrouwelijke gegevens](extra/vertrouwelijke-gegevens.md)
- [Thesauri naast een beheertool](extra/termennetwerk-en-poolparty.md)
- [Semantische diffs](extra/semantische-diffs.md)
- [De wiki](extra/wiki.md)
- [Oefening: mergeconflict in Turtle](oefeningen/mergeconflict-in-turtle.md)
- [Eindopdracht](extra/eindopdracht.md)
- [Quiz per deel](extra/quiz.md)

## Inhoud

- [Deel A: Git en GitHub](deel-a/index.md)
    - [1 Repository inrichten](deel-a/01-repository-inrichten.md)
    - [2 Wijzigingen vastleggen](deel-a/02-wijzigingen-vastleggen.md)
    - [3 Geschiedenis en verschillen](deel-a/03-geschiedenis-en-verschillen.md)
    - [4 Branches en merges](deel-a/04-branches-en-merges.md)
    - [5 Samenwerken op GitHub](deel-a/05-samenwerken-op-github.md)
- [Deel B: Linked data in de praktijk](deel-b/index.md)
    - [6 SPARQL-queries](deel-b/06-sparql-queries.md)
    - [7 SKOS-thesauri](deel-b/07-skos-thesauri.md)
    - [8 RDF, Turtle en TriG](deel-b/08-rdf-turtle-en-trig.md)
    - [9 Ontologieën en SHACL](deel-b/09-ontologieen-en-shacl.md)
    - [10 ReSpec-documentatie](deel-b/10-respec-documentatie.md)
    - [11 ETL-scripts](deel-b/11-etl-scripts.md)
    - [12 Markdown-documentatie](deel-b/12-markdown-documentatie.md)
    - [13 Kwaliteit en verantwoording](deel-b/13-kwaliteit-en-verantwoording.md)
    - [14 Dit naslagwerk als repository](deel-b/14-dit-naslagwerk-als-repository.md)
    - [15 De semantische wijziging](deel-b/15-de-semantische-wijziging.md)
- [Naslag](naslag.md)
