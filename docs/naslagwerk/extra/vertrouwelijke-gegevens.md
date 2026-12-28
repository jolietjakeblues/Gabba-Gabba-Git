# Vertrouwelijke gegevens in Git

Een wachtwoord, token of persoonsgegeven is snel gecommit. Verwijderen uit het volgende bestand is niet genoeg. De waarde blijft in de geschiedenis staan.

## Stap voor stap

1. **Trek het geheim in.** Maak een nieuw wachtwoord of token en blokkeer het oude. Doe dit eerst. Wie de repository al heeft gekloond, heeft het oude geheim.
2. **Haal het uit de bestanden.** Zet het in een bestand dat Git negeert, bijvoorbeeld `.env`, en voeg `.env` toe aan `.gitignore`.
3. **Haal het uit de geschiedenis.** Dit herschrijft de commits. Spreek het af met iedereen die meewerkt.
4. **Controleer.** Zoek in de geschiedenis of het geheim echt weg is.

## De geschiedenis opschonen

Het gereedschap [git-filter-repo](https://github.com/newren/git-filter-repo) is de aanbevolen route. Een eenvoudig voorbeeld dat een bestand uit de hele geschiedenis haalt:

```
git filter-repo --path .env --invert-paths
```

Daarna moet je opnieuw pushen met `--force`. Alle medewerkers moeten daarna opnieuw klonen. Zonder dat zetten ze de oude geschiedenis terug.

Haal je een geheim uit een bestand dat je wel wilt houden? Gebruik dan de opties van `git filter-repo` om tekst te vervangen. Lees eerst de documentatie.

## Wat GitHub zelf doet

- **Secret scanning** zoekt naar bekende soorten tokens in je repository en waarschuwt je.
- **Push protection** kan een push blokkeren als er een herkend geheim in zit. Zet dit aan bij Settings, Code security.

Kijk in de [documentatie van GitHub](https://docs.github.com/code-security/secret-scanning) welke functies voor jouw type account beschikbaar zijn.

## Persoonsgegevens

Persoonsgegevens in een openbare repository zijn publiek. Ook na verwijderen kunnen kopieën bestaan. Overleg met je functionaris gegevensbescherming voordat je zulke gegevens in Git zet. Beperk je liever tot gegevens die je openbaar mag maken.

## Voorkomen

| Maatregel | Hoe |
| --- | --- |
| Geheimen buiten de repository | `.env` in `.gitignore`, voorbeeldbestand `.env.example` zonder waarden |
| Controle voor de commit | Een pre-commit hook die zoekt op patronen |
| Een privérepository voor interne data | Zet de zichtbaarheid goed bij het aanmaken |
| Reviews | Een tweede paar ogen in elke pull request |
| Wachtwoorden en tokens | Gebruik GitHub Secrets voor Actions, niet de workflow zelf |
