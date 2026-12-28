# 14 Dit naslagwerk als repository

## Doel

Na dit hoofdstuk weet je hoe deze handleiding zelf als Git-repository wordt beheerd en met GitHub Pages wordt gepubliceerd. Je kunt een correctie voorstellen en hetzelfde recept gebruiken voor je eigen documentatie.

## Uitleg

Deze handleiding leert je Git en wordt zelf volgens de principes van Git ontwikkeld. Wat je in de hoofdstukken leest, zie je hier terug in de praktijk.

| Hoofdstuk | Zo is het toegepast |
| --- | --- |
| 1 Repository inrichten | Eigen mappen voor `docs/` en `examples/`, `.gitignore` voor `site/` |
| 2 Wijzigingen vastleggen | Elke inhoudelijke wijziging is een eigen commit met een duidelijk bericht |
| 3 Geschiedenis en verschillen | Met `git log` zie je per pagina wie wat wanneer wijzigde |
| 4 Branches en merges | Elke correctie en elk nieuw hoofdstuk krijgt een eigen branch |
| 5 Samenwerken op GitHub | Fouten en vragen komen binnen als issue, wijzigingen als pull request |
| 10 Publiceren | De website komt van GitHub Pages en wordt bij elke push naar `main` vernieuwd |
| 12 Markdown | Alle pagina's zijn Markdown, één zin per regel |
| 13 Kwaliteit | Branch protection, `CODEOWNERS`, releases en `CITATION.cff` |

## Voorbeeldcommando's

### De opbouw van de repository

```
Gabba-Gabba-Git/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── zensical.toml
├── .gitignore
├── .github/workflows/deploy.yml
├── examples/
│   ├── concepten.rq
│   ├── materialen.ttl
│   └── validatie.ttl
└── docs/
    ├── index.md
    ├── basis.md
    ├── installatie.md
    ├── workflow.md
    ├── samenwerken.md
    ├── herstellen.md
    ├── linked-data.md
    ├── oefeningen.md
    ├── cheatsheet.md
    └── naslagwerk/
        ├── index.md
        ├── deel-a/
        ├── deel-b/
        ├── naslag.md
        └── besluiten/
```

Elke pagina is één Markdown-bestand. De website volgt uit die bestanden. De bron is dus altijd de tekst in Git, nooit de website.

### De navigatie

De navigatie staat in `zensical.toml`:

```toml
[project]
site_name = "Gabba Gabba Git"
site_url = "https://jolietjakeblues.github.io/Gabba-Gabba-Git/"
repo_url = "https://github.com/jolietjakeblues/Gabba-Gabba-Git"
nav = [
  { "Home" = "index.md" },
  { "Basis" = "basis.md" },
  { "Naslagwerk" = [
    { "Overzicht" = "naslagwerk/index.md" },
    { "1 Repository inrichten" = "naslagwerk/deel-a/01-repository-inrichten.md" }
  ] }
]
```

In het echte bestand staan alle pagina's in `nav`.

### Lokaal bekijken

```
python -m pip install zensical
zensical serve
```

Open de adresregel die Zensical toont, meestal `http://127.0.0.1:8000/`. Pas je een bestand aan, dan ververst de pagina vanzelf.

### Publiceren met GitHub Pages en Actions

`.github/workflows/deploy.yml` bouwt en publiceert de site bij elke push naar `main`:

```yaml
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m pip install zensical
      - run: zensical build
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

Zet op GitHub bij Settings, Pages de Source op GitHub Actions. Vanaf nu publiceert elke push naar `main` de site.

Wil je dat een kapotte link of ontbrekende pagina de build laat mislukken? Gebruik dan `zensical build --strict`.

### Een correctie voorstellen

```
git clone https://github.com/jolietjakeblues/Gabba-Gabba-Git.git
cd Gabba-Gabba-Git
git switch -c corrigeer-uitvoer-hoofdstuk-3
# bewerk docs/naslagwerk/deel-a/03-geschiedenis-en-verschillen.md
zensical serve
git commit -am "Corrigeer verwachte uitvoer bij git blame"
git push -u origin corrigeer-uitvoer-hoofdstuk-3
```

Open de pull request en vul het sjabloon in. Na review en merge staat de correctie een minuut later op de website.

Wil je een fout melden zonder zelf te wijzigen? Open dan een issue en noem de pagina en het commando.

### De geschiedenis van een pagina

```
git log --oneline -- docs/naslagwerk/deel-a/04-branches-en-merges.md
```

```
9d3e7a2 Corrigeer uitleg fast-forward
b41c0f5 Voeg oefening over mergeconflict toe
5a8e2d1 Voeg hoofdstuk 4 toe
```

De hashes en berichten zijn een voorbeeld.

### Een versie publiceren

```
git tag -a v0.1.0 -m "Eerste versie van het naslagwerk"
git push origin v0.1.0
gh release create v0.1.0 --title "Versie 0.1.0" --generate-notes
```

## Praktijkvoorbeeld: werkafspraken

| Rol | Doet | Gebruikt |
| --- | --- | --- |
| Lezer | Meldt fouten en onduidelijkheden | Issue |
| Auteur | Schrijft en corrigeert pagina's | Branch en pull request |
| Redacteur | Controleert inhoud en voorbeeld, merget | Review en `CODEOWNERS` |

Afspraken die de handleiding betrouwbaar houden:

- Eén onderwerp per pull request.
- Elk commando en elke uitvoer is gecontroleerd in een schone map.
- `CHANGELOG.md` krijgt een regel bij elke inhoudelijke wijziging.
- Een keuze met gevolgen, zoals de keuze voor Zensical, staat in `docs/naslagwerk/besluiten/`.

## Oefening

1. Clone de repository en draai `zensical serve`.
2. Maak een branch en pas een zin aan in `docs/index.md`.
3. Commit, push en open een pull request.
4. Merge en wacht tot de pagina is bijgewerkt.
5. Bekijk met `git log --oneline -- docs/index.md` de geschiedenis van de pagina.

Verwacht resultaat: een website op `https://<jouw-account>.github.io/<repository>/` die bij elke push naar `main` wordt vernieuwd.

Controlevraag: waarom publiceer je via een pull request en niet rechtstreeks op `main`?

Antwoord: in de pull request kijkt iemand mee voordat de tekst live gaat. Met branch protection (hoofdstuk 13) dwing je dat af.
