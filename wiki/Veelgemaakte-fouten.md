# Veelgemaakte fouten

| Fout | Oplossing |
| --- | --- |
| Alles in één commit | Leg in kleine stukken vast met `git add -p` |
| Op `main` werken | `git switch -c korte-naam` voor je begint |
| Een bestand niet gestaged | `git status` voor en na elke commit |
| Conflictmarkeringen laten staan | Zoek op `<<<<<<<` en controleer het bestand met een syntaxiscontrole |
| Pushen zonder eerst te halen | `git pull`, los een conflict op, dan `git push` |
| Een geheim gecommit | Trek het geheim eerst in, haal het daarna uit de geschiedenis |
| Een groot bestand gecommit | Gebruik Git LFS, een release of een archief |
| Een onduidelijk bericht | Schrijf wat je veranderde |
| Een gedeelde commit herschrijven | Gebruik `git revert` |

Twee gewoonten voorkomen bijna alles: draai `git status` voor je iets doet en `git diff --staged` voor je commit.

Uitgebreid: [Veelgemaakte fouten](https://jolietjakeblues.github.io/Gabba-Gabba-Git/naslagwerk/extra/veelgemaakte-fouten/).
