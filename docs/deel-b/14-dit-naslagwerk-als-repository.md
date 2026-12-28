# 14 Dit naslagwerk als repository

## Doel

Na dit hoofdstuk weet je hoe dit naslagwerk zelf als Git-repository wordt beheerd en met GitHub Pages wordt gepubliceerd. Je kunt zelf een correctie voorstellen en hetzelfde recept gebruiken voor je eigen documentatie.

De URL's in dit hoofdstuk gebruiken `organisatie` als plaatshouder. Vervang dat door je eigen GitHub-account of -organisatie.

## Uitleg

Dit naslagwerk leert je Git en wordt zelf volgens de principes van Git ontwikkeld. Wat je in de hoofdstukken leest, zie je hier terug in de praktijk.

| Hoofdstuk | Zo is het toegepast op dit naslagwerk |
| --- | --- |
| 1 Repository inrichten | Eigen mappen per deel, `.gitignore` voor `site/` en `.venv/` |
| 2 Wijzigingen vastleggen | Elke inhoudelijke wijziging is een eigen commit met een duidelijk bericht |
| 3 Geschiedenis en verschillen | Per hoofdstuk bekijk je met `git log` wie wat wanneer wijzigde |
| 4 Branches en merges | Elke correctie en elk nieuw hoofdstuk krijgt een eigen branch |
| 5 Samenwerken op GitHub | Fouten en vragen komen binnen als issue, wijzigingen als pull request |
| 9 SHACL en Actions | `mkdocs build --strict` is de controle die elke pull request moet doorstaan |
| 10 Publiceren | De website komt van GitHub Pages en wordt bij elke merge vernieuwd |
| 12 Markdown | Alle hoofdstukken zijn Markdown, één zin per regel |
| 13 Kwaliteit | Branch protection, `CODEOWNERS`, releases en `CITATION.cff` |

## Voorbeeldcommando's

### De opbouw van de repository

```
git-voor-datamanagers/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
├── LICENSE
├── mkdocs.yml
├── requirements.txt
├── .gitignore
├── .github/
│   ├── CODEOWNERS
│   ├── pull_request_template.md
│   └── workflows/
│       ├── controle.yml
│       └── publiceer.yml
└── docs/
    ├── index.md
    ├── deel-a/
    │   ├── 01-repository-inrichten.md
    │   └── ...
    ├── deel-b/
    │   ├── 06-sparql-queries.md
    │   └── ...
    ├── naslag.md
    └── besluiten/
        └── 0001-gebruik-mkdocs.md
```

Elk hoofdstuk is één Markdown-bestand. De website volgt uit die bestanden. De bron is dus altijd de tekst in Git, nooit de website.

### Instellingen van de site

Maak `mkdocs.yml`:

```yaml
site_name: Git en GitHub voor data- en informatiemanagers
site_url: https://organisatie.github.io/git-voor-datamanagers/
repo_url: https://github.com/organisatie/git-voor-datamanagers
edit_uri: edit/main/docs/

theme:
  name: material
  language: nl

nav:
  - Overzicht: index.md
  - Deel A, Git en GitHub:
      - 1 Repository inrichten: deel-a/01-repository-inrichten.md
  - Deel B, Linked data in de praktijk:
      - 6 SPARQL-queries: deel-b/06-sparql-queries.md
  - Naslag: naslag.md
```

In het echte bestand staan alle hoofdstukken in `nav`. Met `edit_uri` krijgt elke pagina een potlood-knop die rechtstreeks naar de bron op GitHub leidt. Daar kan een lezer een voorstel voor een wijziging doen.

Maak `requirements.txt`. Leg versies vast met `pip freeze`, zoals in hoofdstuk 11.

```
mkdocs-material
```

### Lokaal bekijken

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

De uitvoer lijkt hierop. De tijden en pagina's verschillen.

```
INFO    -  Building documentation...
INFO    -  Cleaning site directory
INFO    -  Documentation built in 0.45 seconds
INFO    -  [14:20:11] Watching paths for changes: 'docs', 'mkdocs.yml'
INFO    -  [14:20:11] Serving on http://127.0.0.1:8000/
```

Open `http://127.0.0.1:8000/`. Pas je een bestand aan, dan ververst de pagina vanzelf.

### Een controle bij elke pull request

Maak `.github/workflows/controle.yml`. De optie `--strict` laat het bouwen mislukken bij een kapotte link of een ontbrekende pagina.

```yaml
name: Controleer de website

on:
  pull_request:

jobs:
  bouw:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: mkdocs build --strict
```

### Publiceren met GitHub Pages en Actions

Maak `.github/workflows/publiceer.yml`:

```yaml
name: Publiceer de website

on:
  push:
    branches: [main]

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: true

jobs:
  bouw:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: mkdocs build --strict
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site

  publiceer:
    needs: bouw
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

Zet daarna op GitHub bij Settings, Pages de Source op GitHub Actions. Vanaf nu publiceert elke merge naar `main` de site.

Anders dan in hoofdstuk 10 komt de website hier niet uit een map in de repository. Een Action bouwt hem eerst. Daarom kun je ook hier de uitkomst controleren vóór je publiceert.

### Een correctie voorstellen

```
git clone https://github.com/organisatie/git-voor-datamanagers.git
cd git-voor-datamanagers
git switch -c corrigeer-uitvoer-hoofdstuk-3
# bewerk docs/deel-a/03-geschiedenis-en-verschillen.md
mkdocs serve
git commit -am "Corrigeer verwachte uitvoer bij git blame"
git push -u origin corrigeer-uitvoer-hoofdstuk-3
```

Open de pull request en vul het sjabloon in. De check `bouw` draait automatisch. Na review en merge staat de correctie een minuut later op de website.

Wil je een fout melden zonder zelf te wijzigen? Open dan een issue en noem het hoofdstuk en het commando.

### De geschiedenis van een hoofdstuk

```
git log --oneline -- docs/deel-a/04-branches-en-merges.md
```

```
9d3e7a2 Corrigeer uitleg fast-forward
b41c0f5 Voeg oefening over mergeconflict toe
5a8e2d1 Voeg hoofdstuk 4 toe
```

De hashes en berichten zijn een voorbeeld.

### Een versie van het naslagwerk publiceren

```
git tag -a v1.0.0 -m "Eerste volledige versie"
git push origin v1.0.0
gh release create v1.0.0 --title "Versie 1.0.0" --generate-notes
```

## Praktijkvoorbeeld: werkafspraken

| Rol | Doet | Gebruikt |
| --- | --- | --- |
| Lezer | Meldt fouten en onduidelijkheden | Issue |
| Auteur | Schrijft en corrigeert hoofdstukken | Branch en pull request |
| Redacteur | Controleert inhoud en voorbeeld, merget | Review en `CODEOWNERS` |

Afspraken die het naslagwerk betrouwbaar houden:

- Eén onderwerp per pull request.
- Elk commando en elke uitvoer is gecontroleerd in een schone map.
- `CHANGELOG.md` krijgt een regel bij elke inhoudelijke wijziging.
- Een keuze met gevolgen, zoals de keuze voor MkDocs, staat in `docs/besluiten/`.

Een volgende stap: laat een workflow de voorbeeldcommando's uit hoofdstuk 1 tot en met 4 in een lege map uitvoeren. Dan merk je meteen als een commando niet meer klopt met een nieuwe versie van Git.

## Oefening

1. Maak een repository `git-voor-datamanagers` met `mkdocs.yml`, `requirements.txt` en `docs/index.md`.
2. Draai `mkdocs serve` en bekijk de site.
3. Voeg de twee workflows toe en zet Pages op GitHub Actions.
4. Pas op een branch een zin in `docs/index.md` aan. Open een pull request en kijk of de check slaagt.
5. Merge en wacht tot de pagina is bijgewerkt.
6. Bekijk met `git log --oneline -- docs/index.md` de geschiedenis van de pagina.

Verwacht resultaat: een website op `https://<jouw-account>.github.io/git-voor-datamanagers/` die bij elke merge naar `main` wordt vernieuwd.

Controlevraag: waarom gebruik je `mkdocs build --strict`?

Antwoord: de build mislukt bij een kapotte link of een ontbrekende pagina. Je ziet de fout in de pull request, vóórdat lezers hem op de website tegenkomen.
