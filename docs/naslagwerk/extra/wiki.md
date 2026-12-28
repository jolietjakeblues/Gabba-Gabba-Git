# De wiki

## Doel

Na dit hoofdstuk weet je wanneer je een wiki gebruikt en wanneer je documentatie in de repository zelf houdt. Je vult een wiki met de terminal.

## De wiki

Elke GitHub-repository kan een wiki hebben. Een wiki is zelf een Git-repository met Markdown-bestanden. Je bewerkt hem op de website of lokaal.

| Kies | Wanneer |
| --- | --- |
| Documentatie in de repository (`docs/`) | Tekst die mee moet met de code of data, met review via pull request |
| Wiki | Korte, snel te wijzigen pagina's waar geen review nodig is |

In dit project is de wiki een korte ingang met verwijzingen naar de website. De bron van de handleiding blijft `docs/`.

### De wiki vullen

De wiki-repository bestaat pas nadat je de eerste pagina op GitHub hebt gemaakt.

1. Zet bij Settings, Features de optie Wikis aan.
2. Open het tabblad Wiki en kies Create the first page. Sla een lege Home-pagina op.
3. Clone de wiki en kopieer de bestanden uit de map `wiki/`:

```
git clone https://github.com/jolietjakeblues/Gabba-Gabba-Git.wiki.git
cp Gabba-Gabba-Git/wiki/*.md Gabba-Gabba-Git.wiki/
cd Gabba-Gabba-Git.wiki
git add .
git commit -m "Vul de wiki met de snelle ingang"
git push
```

Op Windows in PowerShell gebruik je `Copy-Item ..\Gabba-Gabba-Git\wiki\*.md .` in plaats van `cp`. Een wikipagina `Veelgemaakte-fouten.md` heet op de wiki "Veelgemaakte fouten". De bestanden `_Sidebar.md` en `_Footer.md` vormen de zijbalk en voet.

## Oefening

1. Maak een wikipagina op GitHub.
2. Clone de wiki en bekijk de geschiedenis met `git log`.
3. Wijzig de pagina in een teksteditor, commit en push.

Controlevraag: waarom zet je de handleiding zelf niet in de wiki?

Antwoord: een wiki kent geen pull requests. Je mist daardoor review en de controle die de site bouwt.
