# Gabba Gabba Git

*Hey! Ho! Let's Go!*

**Git voor mensen die betekenis beheren.**

Je hoeft geen programmeur te zijn om Git te gebruiken. Wie betekenis beheert, hoort erbij.

Git en GitHub voor data- en informatiemanagers. Versiebeheer, samenwerking, kwaliteitscontrole en verantwoording voor thesauri, linked data, ontologieën, queries en documentatie. Geen handleiding voor softwareontwikkelaars.

[![Publiceer de website](https://github.com/jolietjakeblues/Gabba-Gabba-Git/actions/workflows/deploy.yml/badge.svg)](https://github.com/jolietjakeblues/Gabba-Gabba-Git/actions/workflows/deploy.yml)

**Lees de handleiding: [jolietjakeblues.github.io/Gabba-Gabba-Git](https://jolietjakeblues.github.io/Gabba-Gabba-Git/)**

## Voor wie

Je beheert thesauri, datasets, ontologieën of documentatie en wilt kunnen zien wat is gewijzigd, wanneer, door wie en waarom. Je hoeft niet te kunnen programmeren. Alle voorbeelden gebruiken fictieve erfgoeddata.

## Wat staat erin

| Onderdeel | Inhoud |
| --- | --- |
| [Handleiding](docs/index.md) | Acht korte pagina's: basis, installatie, workflow, samenwerken, herstellen, linked data, oefeningen, cheatsheet |
| [Naslagwerk](docs/naslagwerk/index.md) | 15 hoofdstukken met voorbeeldcommando's, verwachte uitvoer en oefeningen, van Git-basis tot SPARQL, SKOS, SHACL, ReSpec en ETL |
| [Kies je route](docs/naslagwerk/extra/kies-je-route.md) | Welke hoofdstukken bij jouw rol passen |
| [Eindopdracht](docs/naslagwerk/extra/eindopdracht.md) | Een concept toevoegen, een controle laten falen, repareren, reviewen en publiceren |
| [Mergeconflict in Turtle](docs/naslagwerk/oefeningen/mergeconflict-in-turtle.md) | Een conflict veroorzaken en oplossen |
| [`erfgoedlab`](https://github.com/jolietjakeblues/erfgoedlab) | Sjabloonrepository met thesaurus, shapes, ontologie, queries, ETL en controles. Kies "Use this template". |

## Beginnen

Kies een route:

1. **Nieuw met Git?** Lees [Basis](docs/basis.md), [Installatie](docs/installatie.md) en [Dagelijkse workflow](docs/workflow.md).
2. **Liever met knoppen?** Lees [Git met knoppen](docs/naslagwerk/extra/git-met-knoppen.md).
3. **Alles al eens gedaan?** Ga naar [Linked data](docs/linked-data.md) of het [naslagwerk](docs/naslagwerk/index.md).
4. **Iets misgegaan?** Lees [Ik heb iets verkeerd gedaan, wat nu?](docs/naslagwerk/extra/wat-nu.md).

## Oefenen met de sjabloonrepository

Maak je eigen kopie van [erfgoedlab](https://github.com/jolietjakeblues/erfgoedlab) met de knop "Use this template" op GitHub, of met `gh`:

```bash
gh repo create mijn-erfgoedlab --template jolietjakeblues/erfgoedlab --public --clone
cd mijn-erfgoedlab
python -m pip install -r requirements.txt
python controle/syntaxis.py
pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

Verwacht: vier keer `ok`, en `Conforms: True` met één waarschuwing over `ex:schilder`.

## De site lokaal bekijken

```bash
python -m pip install zensical
zensical serve
```

Open daarna het adres dat Zensical toont, meestal `http://127.0.0.1:8000/`. Met `zensical build --strict` bouw je de site en stopt de build bij een kapotte link.

## Hoe dit project zelf werkt

Deze handleiding is een Git-repository en leert wat ze zelf doet:

- Elke pagina is een Markdown-bestand in `docs/`.
- Een wijziging gaat via een branch en een pull request.
- Een GitHub Action bouwt de site met Zensical en publiceert hem met GitHub Pages.
- `CHANGELOG.md` houdt de wijzigingen bij. Keuzes met gevolgen staan in [`docs/naslagwerk/besluiten`](docs/naslagwerk/besluiten).

Het publiceren stel je in bij Settings, Pages, Source: GitHub Actions.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md). Een fout gevonden? Open een issue met de pagina en het commando erbij. Op elke pagina staat een potloodknop die naar de bron op GitHub leidt.

## Citeren

Zie [CITATION.cff](CITATION.cff). GitHub toont daarmee de knop "Cite this repository".

## Status

Huidige versie: **v0.9.0**. De structuur is compleet. De uitvoer in het naslagwerk is deels met de hand geschreven. Hoofdstuk 1 en 2 zijn getest met `examples/erfgoedlab/controle/test-oefeningen.py`. De rest wordt gecontroleerd in een lege map, dat is het werk voor v1.0.0. Meld afwijkingen als issue.

## Licentie

- Tekst en documentatie: [CC BY 4.0](LICENSE).
- Voorbeeldbestanden en scripts in `examples/`: [CC0 1.0](examples/LICENSE).
