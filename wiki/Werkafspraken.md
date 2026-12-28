# Werkafspraken

Zo werken we aan deze handleiding.

| Rol | Doet | Gebruikt |
| --- | --- | --- |
| Lezer | Meldt fouten en onduidelijkheden | Issue |
| Auteur | Schrijft en corrigeert pagina's | Branch en pull request |
| Redacteur | Controleert inhoud en voorbeeld, voegt samen | Review |

## Afspraken

- Eén onderwerp per pull request.
- Elk commando en elke uitvoer is gecontroleerd in een lege map.
- `CHANGELOG.md` krijgt een regel bij elke inhoudelijke wijziging.
- Een keuze met gevolgen staat in `docs/naslagwerk/besluiten/`.
- Alleen fictieve of aantoonbaar open gegevens.

## Een wijziging voorstellen

```
git switch -c corrigeer-hoofdstuk-3
# bewerk het bestand in docs/
zensical build --strict
git commit -am "Corrigeer verwachte uitvoer bij git blame"
git push -u origin corrigeer-hoofdstuk-3
```

Open een pull request en vul het sjabloon in.
