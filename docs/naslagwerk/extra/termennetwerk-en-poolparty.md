# Thesauri in Git naast een beheertool

Veel organisaties beheren thesauri in een beheertool, bijvoorbeeld PoolParty. Dit hoofdstuk beschrijft hoe Git daar naast past. Het beschrijft een werkwijze en geen functies van een bepaalde tool. Controleer in de documentatie van jouw tool wat mogelijk is.

## Twee rollen

| Rol | Beheertool | Git |
| --- | --- | --- |
| Redactie van concepten | Hier | Nee |
| Goedkeuringsworkflow | Hier | Nee |
| Volledige geschiedenis van de gepubliceerde export | Beperkt | Hier |
| Review van de wijzigingen tussen twee versies | Nee | Hier |
| Automatische controles (SHACL, queries) | Soms | Hier |
| Publicatie van documentatie | Nee | Hier |

Git komt niet in de plaats van de beheertool. Het bewaart en controleert wat de tool oplevert.

## De werkwijze

1. Redacteurs werken in de beheertool.
2. Op een vast moment exporteer je de thesaurus als Turtle.
3. Je legt de export vast in Git op een eigen branch.
4. Een pull request toont wat er veranderd is. Een automatische controle valideert de export.
5. Na review voeg je samen en maak je een tag, bijvoorbeeld `thesaurus-v2026.12`.

```
git switch -c export-2026-12
# kopieer de export naar thesaurus/ambachten.ttl
git diff --stat
git add thesaurus/ambachten.ttl
git commit -m "Voeg export van december 2026 toe"
git push -u origin export-2026-12
```

## Regels die ruzie voorkomen

- **Eén bron.** Wijzig concepten alleen in de beheertool. Een wijziging in het Turtle-bestand raakt anders kwijt bij de volgende export.
- **Stabiele export.** Gebruik steeds dezelfde exportinstellingen, zodat de diff klein blijft.
- **Semantische diff.** Als de volgorde per export verandert, gebruik dan [de semantische vergelijking](semantische-diffs.md).
- **Vaste URI's.** Een concept houdt zijn URI bij hernoemen. Anders ziet Git een verwijdering en een nieuw concept.

## Wat de diff je laat zien

Een tekstdiff van een export geeft vooral ruis. Een semantische diff geeft een bruikbaar overzicht. Dit is een voorbeeld van wat er na een nieuwe alternatieve term verschijnt:

```
+ ex:smid skos:altLabel "smeder"@nl

0 verwijderd, 1 toegevoegd, 23 ongewijzigd.
```

## Het Termennetwerk

Gebruik je thesauri in een netwerk van termen, dan zijn de URI's je contract met afnemers. Leg vast in Git wat er is gewijzigd aan URI's, labels en relaties, zodat afnemers dit kunnen nalezen. Gebruik een changelog per release.

| Wijziging | Gevolg voor afnemers |
| --- | --- |
| Label aangepast | Klein, URI blijft gelijk |
| Definitie aangepast | Klein, vermeld in de changelog |
| Concept verplaatst in de hiërarchie | Middel, queries met `skos:broader*` kunnen anders uitvallen |
| Concept afgeraden | Middel, verwijs naar het vervangende concept |
| URI veranderd | Groot, vermijd dit |
