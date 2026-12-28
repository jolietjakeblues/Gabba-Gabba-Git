# Git en GitHub voor data- en informatiemanagers

Een naslagwerk over Git en GitHub voor wie thesauri, linked data, ontologieën en documentatie beheert. Geen handleiding voor softwareontwikkelaars.

Elk hoofdstuk heeft doel, uitleg, voorbeeldcommando's met verwachte uitvoer, een praktijkvoorbeeld en een oefening. Alle voorbeelden gebruiken fictieve erfgoeddata (`https://example.org/ambachten/`).

## Inhoud

- Deel A: Git en GitHub (hoofdstuk 1 tot en met 5)
- Deel B: Linked data in de praktijk (SPARQL, SKOS, RDF/Turtle/TriG, SHACL, ReSpec, ETL, Markdown, kwaliteit, deze repository)
- Naslag: spiekbriefje, problemen oplossen, woordenlijst, bronnen

## Website

Na het instellen van GitHub Pages staat de site op `https://ORGANISATIE.github.io/git-voor-datamanagers/`.

## Lokaal bekijken

```
python -m venv .venv
.venv\Scripts\activate        # op macOS en Linux: source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Open daarna `http://127.0.0.1:8000/`.

## Bijdragen

Zie [CONTRIBUTING.md](CONTRIBUTING.md).

## Licentie

Tekst: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Zie [LICENSE](LICENSE).
