# Bijdragen

Maak een branch, beschrijf je wijziging en open een pull request. Gebruik uitsluitend fictieve of aantoonbaar open gegevens. Controleer commando’s en inhoud vóór publicatie.


## Werkwijze

1. Maak een branch: `git switch -c corrigeer-hoofdstuk-3`.
2. Pas het Markdown-bestand in `docs/` aan. Schrijf één zin per regel.
3. Bekijk het resultaat met `zensical serve`.
4. Draai `zensical build --strict`. De build moet slagen.
5. Leg vast met een duidelijk bericht, bijvoorbeeld `Corrigeer verwachte uitvoer bij git blame`.
6. Push en open een pull request.

## Afspraken

- Eén onderwerp per pull request.
- Controleer elk commando en elke uitvoer in een lege map. Voor hoofdstuk 1 en 2 doet `examples/erfgoedlab/controle/test-oefeningen.py` dat.
- Voeg een regel toe aan `CHANGELOG.md` bij een inhoudelijke wijziging.
- Leg een keuze met gevolgen vast in `docs/naslagwerk/besluiten/`.
- Gebruik uitsluitend fictieve of aantoonbaar open gegevens.
