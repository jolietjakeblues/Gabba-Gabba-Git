# Veelgemaakte fouten

Tien fouten die bij elke groep beginners voorkomen. Elke fout heeft een herkenning en een oplossing.

| # | Fout | Je herkent het aan | Oplossing |
| --- | --- | --- | --- |
| 1 | Alles in één commit stoppen | Een bericht als "wijzigingen" met 40 bestanden | Leg in kleine stukken vast met `git add -p` of per bestand |
| 2 | Op `main` werken | Geen branch, geen review | `git switch -c korte-naam` voordat je begint |
| 3 | Een bestand vergeten te stagen | Het staat niet in de commit | `git status` vóór en na elke commit |
| 4 | `git add .` met rommel erbij | Tijdelijke bestanden in de commit | Zet ze in `.gitignore`, haal ze uit het staging area met `git restore --staged bestand` |
| 5 | Conflictmarkeringen laten staan | `<<<<<<<` in je Turtle-bestand | Zoek erop, zie de [oefening](../oefeningen/mergeconflict-in-turtle.md) |
| 6 | Pushen zonder eerst te halen | Melding "rejected, fetch first" | `git pull` en los een eventueel conflict op, daarna `git push` |
| 7 | Een geheim committen | Een wachtwoord of token in een bestand | Zie [Vertrouwelijke gegevens](vertrouwelijke-gegevens.md). Trek het geheim eerst in |
| 8 | Een groot bestand committen | Push wordt geweigerd boven 100 MB | Zie [Grote bestanden](grote-bestanden.md) |
| 9 | Een onduidelijk commitbericht | "fix", "update", "nieuwe versie" | Schrijf wat je veranderde: "Corrigeer prefLabel van smid" |
| 10 | Een gedeelde commit herschrijven | `--force` na `--amend` of `reset` | Herschrijf alleen wat nog niet gedeeld is. Gebruik anders `git revert` |

## Twee gewoonten die bijna alles voorkomen

1. Draai `git status` voor je iets doet.
2. Draai `git diff --staged` voor je commit.

Met die twee zie je wat Git gaat doen, voordat het gebeurt.
