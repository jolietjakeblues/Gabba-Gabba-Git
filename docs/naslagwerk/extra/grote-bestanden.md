# Grote bestanden en dumps

Git is gemaakt voor tekst. Grote bestanden maken een repository traag en blijven voor altijd in de geschiedenis.

## Grenzen op GitHub

| Grens | Wat er gebeurt |
| --- | --- |
| Meer dan 50 MB | GitHub toont een waarschuwing bij het pushen |
| Meer dan 100 MB | GitHub weigert de push |
| Repository groter dan ongeveer 1 GB | GitHub raadt aan om te verkleinen |

De grenzen kunnen veranderen. Controleer ze in de [documentatie van GitHub](https://docs.github.com/repositories/working-with-files/managing-large-files/about-large-files-on-github).

## Waar hoort welk bestand?

| Bestand | Past in Git? | Beter |
| --- | --- | --- |
| Thesaurus in Turtle | Ja, als hij niet enorm is | Git |
| Dataset van enkele MB | Ja | Git |
| Volledige dump van miljoenen triples | Nee | Release op GitHub, of een archief als Zenodo |
| Binaire bestanden (zip, afbeeldingen, pdf) | Soms, als ze weinig veranderen | Git LFS |
| Tussenresultaten van een script | Nee | `.gitignore`, reproduceer ze met het script |

## Drie routes

1. **Niet opslaan, maar reproduceren.** Leg het script en de bron vast. Genereer het bestand zelf. Zie hoofdstuk 11.
2. **Bijlage bij een release.** Een release op GitHub kan grote bestanden als bijlage dragen, buiten de geschiedenis van de repository.
3. **Git LFS.** Git bewaart een kleine verwijzing. Het bestand zelf staat op een aparte opslag.

```
git lfs install
git lfs track "*.nt.gz"
git add .gitattributes
git add dump.nt.gz
git commit -m "Voeg dump toe met Git LFS"
```

`git lfs track` schrijft een regel in `.gitattributes`. Commit dat bestand mee. Git LFS vraagt om een eigen installatie en heeft een eigen opslaglimiet bij GitHub.

## Een groot bestand per ongeluk vastgelegd

Ben je nog niet gepusht? Haal het bestand uit de commit:

```
git rm --cached dump.nt.gz
git commit --amend --no-edit
```

Is het al gepusht? Dan zit het in de geschiedenis. Zie [Vertrouwelijke gegevens](vertrouwelijke-gegevens.md) voor de aanpak met herschrijven van de geschiedenis.

## Een DOI voor een dataset

Wil je een versie van een dataset citeerbaar maken? Koppel de repository aan Zenodo en maak een release. Zie hoofdstuk 13.
