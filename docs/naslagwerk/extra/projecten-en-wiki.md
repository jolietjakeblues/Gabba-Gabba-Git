# Werk plannen met GitHub Projects en de wiki

## Doel

Na dit hoofdstuk plan je werk aan een repository met issues en een projectbord. Je weet ook wanneer je een wiki gebruikt en wanneer je documentatie in de repository zelf houdt.

## Issues en het bord

Een **issue** is een taak, vraag of melding. Een **project** is een bord dat issues en pull requests toont in kolommen. Een pull request die `Closes #12` in de beschrijving heeft, sluit issue 12 bij het samenvoegen.

### Een bord inrichten

1. Ga naar je profiel of organisatie, tabblad Projects, New project.
2. Kies de sjabloon Board.
3. Gebruik deze kolommen via het veld Status:

| Kolom | Betekenis |
| --- | --- |
| Backlog | Ideeën en nog niet gepland werk |
| Gepland | Voor de komende periode gekozen |
| Bezig | Iemand werkt eraan, meestal met een branch |
| Review | Pull request staat open |
| Klaar | Samengevoegd of afgerond |

4. Voeg een veld toe voor het type: `inhoud`, `test`, `infra`, `site`.
5. Zet de ingebouwde automatisering aan die gesloten issues naar Klaar verplaatst.

Menu's en namen veranderen. Kijk in de [documentatie van GitHub Projects](https://docs.github.com/issues/planning-and-tracking-with-projects) voor de actuele stappen.

## Voorbeeld: dit project

De map `project/` bevat een voorbeeldbacklog met 20 taken voor deze handleiding. Voorbeelden:

| Taak | Type |
| --- | --- |
| Controleer de uitvoer van hoofdstuk 3 | test |
| Verplaats `controle.yml` naar `.github/workflows` | infra |
| Controleer het stroomschema op de pagina Wat nu | site |
| Controleer de knoppen in GitHub Desktop en VS Code | inhoud |

Het script maakt de labels en issues aan met de GitHub CLI. Doe eerst een proefrun.

```
python project/maak-issues.py --dry-run
```

De proefrun toont de `gh`-commando's zonder iets aan te maken. De eerste regels:

```
gh label create inhoud --repo jolietjakeblues/Gabba-Gabba-Git --color 0E8A16 --description "Tekst, uitleg en voorbeelden" --force
gh label create test --repo jolietjakeblues/Gabba-Gabba-Git --color 1D76DB --description "Commando's en uitvoer controleren" --force
```

Tevreden? Maak ze echt aan en voeg ze toe aan je project:

```
gh auth refresh -s project
python project/maak-issues.py --project 1
```

Het nummer van je project staat in de adresregel van het bord. Het script past `REPO` en `OWNER` bovenaan aan als je een andere repository gebruikt.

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

1. Maak een eigen project met de vijf kolommen.
2. Maak drie issues en sleep ze door de kolommen.
3. Open een pull request met `Closes #<nummer>` in de beschrijving. Voeg samen en kijk waar het issue naartoe gaat.
4. Maak een wikipagina en bekijk haar geschiedenis met `git log` in de gekloonde wiki.

Controlevraag: waarom zet je de handleiding zelf niet in de wiki?

Antwoord: een wiki kent geen pull requests. Je mist daardoor review en de controle die de site bouwt.
