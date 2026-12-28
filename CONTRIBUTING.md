# Bijdragen

Dit naslagwerk wordt beheerd zoals het zelf leert: met Git en GitHub.

## Een fout of vraag melden

Open een issue. Noem het hoofdstuk en het commando.

## Een wijziging voorstellen

1. Maak een branch: `git switch -c corrigeer-uitvoer-hoofdstuk-3`
2. Pas het Markdown-bestand in `docs/` aan. Schrijf één zin per regel.
3. Bekijk het resultaat: `mkdocs serve`
4. Leg vast met een duidelijk bericht: `git commit -am "Corrigeer verwachte uitvoer bij git blame"`
5. Push en open een pull request. Vul het sjabloon in.

## Afspraken

- Eén onderwerp per pull request.
- Controleer elk commando en elke uitvoer in een schone map.
- Voeg een regel toe aan `CHANGELOG.md` bij een inhoudelijke wijziging.
- Leg een keuze met gevolgen vast in `docs/besluiten/`.
