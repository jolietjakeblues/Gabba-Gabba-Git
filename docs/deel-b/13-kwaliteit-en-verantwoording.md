# 13 Kwaliteit en verantwoording

## Doel

Na dit hoofdstuk gebruik je GitHub als kwaliteitspoort en als verantwoording voor je linked data. Je dwingt reviews af, laat controles automatisch draaien, publiceert versies en maakt ze citeerbaar.

## Uitleg

Kwaliteit bewaak je in vier lagen. Elke laag vangt andere fouten.

| Laag | Middel | Vangt |
| --- | --- | --- |
| Lokaal | Hook met `riot --validate` (hoofdstuk 8) | Syntaxisfouten vóór de commit |
| Automatisch | GitHub Actions (hoofdstuk 9) | Regelschendingen, ontbrekende velden |
| Menselijk | Pull request met review | Inhoudelijke fouten, betekenis, keuzes |
| Formeel | Release met tag | Wat is er gepubliceerd, en wanneer |

Zo beantwoord je vragen over verantwoording:

| Vraag | Antwoord uit Git en GitHub |
| --- | --- |
| Wie wijzigde dit? | `git blame` en de auteur van de commit |
| Waarom? | Commitbericht, pull request en issue |
| Wie keurde het goed? | De review in de pull request |
| Is het gecontroleerd? | Het resultaat van de checks |
| Welke versie is gepubliceerd? | Tag en release |
| Hoe verwijs ik ernaar? | `CITATION.cff` en een DOI |

## Voorbeeldcommando's

### Branch protection

Met branch protection kan niemand rechtstreeks op `main` pushen. Elke wijziging gaat via een pull request. Je stelt het in op GitHub, niet met een commando.

1. Ga naar Settings, Branches (of Rules, Rulesets).
2. Voeg een regel toe voor `main`.
3. Zet aan: Require a pull request before merging.
4. Zet aan: Require approvals, met minimaal 1.
5. Zet aan: Require status checks to pass, en kies de controle `shacl`.
6. Zet aan: Require conversation resolution before merging.

Bij privé-repositories hangt het af van je abonnement of dit beschikbaar is. Bij publieke repositories kan het altijd.

Probeer daarna rechtstreeks naar `main` te pushen. Je krijgt een melding als deze. De tekst verschilt per instelling:

```
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: error: Changes must be made through a pull request.
```

### Eigenaren per map met CODEOWNERS

Maak `.github/CODEOWNERS`. De teamnamen zijn fictief.

```
# Wie moet meekijken bij wijzigingen?
/thesaurus/   @organisatie/thesauri-team
/queries/     @organisatie/thesauri-team
/ontologie/   @organisatie/data-architecten
/shapes/      @organisatie/data-architecten
/docs/        @organisatie/documentatie
```

Zet in de branch protection ook aan: Require review from Code Owners. Dan kan een wijziging in `thesaurus/` pas worden samengevoegd als het thesauri-team heeft goedgekeurd.

### Sjablonen voor pull requests en issues

Maak `.github/pull_request_template.md`. GitHub zet deze tekst automatisch in elke nieuwe pull request.

```markdown
## Wat verandert er

## Waarom
Closes #

## Checklist
- [ ] Turtle is geldig
- [ ] SHACL-validatie slaagt
- [ ] Queries in `queries/` zijn gecontroleerd
- [ ] `CHANGELOG.md` is bijgewerkt
- [ ] Documentatie en specificatie zijn bijgewerkt
```

Maak voor voorstellen van anderen een sjabloon `.github/ISSUE_TEMPLATE/conceptvoorstel.md`:

```markdown
---
name: Conceptvoorstel
about: Stel een nieuw concept voor in de thesaurus
labels: voorstel
---

**Voorgestelde term**

**Definitie**

**Bovenliggend concept**

**Bron**
```

### Controles uitbreiden

In hoofdstuk 9 draaide alleen SHACL. Voeg een syntaxiscontrole en een controlequery toe. Een lege uitkomst van de query is goed. Staat er een rij in, dan mislukt de controle.

Vervang `.github/workflows/valideer.yml` door:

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
      - run: pip install pyshacl rdflib
      - name: Controleer de syntaxis
        run: |
          python - <<'EOF'
          import glob
          from rdflib import Dataset, Graph
          for pad in glob.glob("**/*.ttl", recursive=True):
              Graph().parse(pad)
          for pad in glob.glob("**/*.trig", recursive=True):
              Dataset().parse(pad, format="trig")
          print("Syntaxis in orde")
          EOF
      - name: Valideer tegen de shapes
        run: pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
      - name: Controleer concepten zonder Nederlands label
        run: |
          python - <<'EOF'
          from rdflib import Graph
          g = Graph().parse("thesaurus/ambachten.ttl")
          tekst = open("queries/concepten-zonder-nl-label.rq", encoding="utf-8").read()
          rijen = list(g.query(tekst))
          assert not rijen, f"{len(rijen)} concepten zonder Nederlands prefLabel"
          EOF
```

Bij een fout toont GitHub in de pull request een rood kruis. In het logboek van de stap staat bijvoorbeeld:

```
AssertionError: 1 concepten zonder Nederlands prefLabel
```

### Een versie publiceren met een release

Een release is een tag met een pagina op GitHub waar je bestanden aan hangt. De tag maakte je in hoofdstuk 7.

```
gh release create v0.1.0 thesaurus/ambachten.ttl \
  --title "Ambachten 0.1.0" \
  --notes "Zie CHANGELOG.md voor de wijzigingen."
```

```
https://github.com/organisatie/erfgoedlab/releases/tag/v0.1.0
```

Het bestand is nu aan de release gehangen. Grote dumps die niet in Git passen, zet je ook zo bij een release. Met `--generate-notes` laat GitHub de beschrijving samenstellen uit de samengevoegde pull requests.

### Citeerbaar maken

Maak `CITATION.cff`:

```yaml
cff-version: 1.2.0
message: "Verwijs naar deze thesaurus met onderstaande gegevens."
title: "Thesaurus Ambachten"
version: 0.1.0
date-released: 2026-12-20
authors:
  - family-names: Achternaam
    given-names: Voornaam
license: CC0-1.0
repository-code: "https://github.com/organisatie/erfgoedlab"
```

GitHub toont daarna op de repositorypagina de knop Cite this repository.

Wil je een blijvende verwijzing met een DOI? Koppel de repository dan aan Zenodo:

1. Log in bij Zenodo met je GitHub-account.
2. Zet de repository aan in de lijst van GitHub-repositories.
3. Maak een release op GitHub. Zenodo archiveert die en geeft hem een DOI.

Die gearchiveerde versie verandert daarna niet meer.

### Ondertekende commits (optioneel)

Met een handtekening bewijs je dat een commit van jou komt. GitHub toont dan een badge Verified. Dit kan met je SSH-sleutel:

```
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true
```

Voeg dezelfde sleutel ook toe op GitHub, onder Settings, SSH and GPG keys, met het type Signing Key.

## Praktijkvoorbeeld: waarom is smeder afgeraden?

Een gebruiker van je thesaurus vraagt waarom `smeder` niet meer wordt gebruikt. Met Git en GitHub volg je de redenering terug.

```
git log -S"dct:isReplacedBy ex:smid" --format="%h %an %ad %s" --date=short
```

```
c7d2e91 Voornaam Achternaam 2026-12-13 Raad smeder af, vervangen door smid
```

| Stap | Waar | Je vindt |
| --- | --- | --- |
| 1 | Commit `c7d2e91` | Wie en wanneer |
| 2 | Pull request bij die commit | De beschrijving en de reden |
| 3 | Gekoppeld issue | Wie het vroeg en de discussie |
| 4 | Review in de pull request | Wie goedkeurde en welke opmerkingen er waren |
| 5 | Checks | Dat de validatie slaagde |
| 6 | Release `v0.1.0` | In welke gepubliceerde versie het zit |

Op de commitpagina op GitHub staat een link naar de pull request.

## Oefening

1. Maak `.github/CODEOWNERS` met je eigen gebruikersnaam voor `/thesaurus/`.
2. Maak het pull request-sjabloon.
3. Zet branch protection aan met een verplichte pull request en de check `shacl`.
4. Probeer rechtstreeks naar `main` te pushen en lees de melding.
5. Maak een branch waarin een concept geen prefLabel heeft. Open een pull request en kijk hoe de controle faalt. Herstel het en kijk of ze slaagt.
6. Maak `CITATION.cff` en een release `v0.1.0`.

Verwacht resultaat bij stap 4: een melding dat de branch beschermd is. Bij stap 5: een rood kruis, daarna een groen vinkje.

Controlevraag: welke laag vangt een spelfout in een definitie, en welke een syntaxisfout?

Antwoord: een syntaxisfout vangt de hook of de automatische controle. Een spelfout in een definitie is voor die controles gewoon geldige tekst. Dat vangt de menselijke review.
