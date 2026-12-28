# Git en GitHub: het mentale model

Git is een lokaal versiebeheersysteem. GitHub is een platform waarop je Git-repositories kunt delen en gezamenlijk beheren. Git werkt ook zonder GitHub.

## Vier plekken

![Van werkbestand naar GitHub](workflow.svg)

| Plek | Betekenis |
|---|---|
| Working directory | Bestanden die je bewerkt |
| Staging area | De inhoud die je voor de volgende commit selecteert |
| Local repository | Lokale geschiedenis van commits |
| Remote repository | Gedeelde repository op bijvoorbeeld GitHub |

Een commit legt een momentopname van de geselecteerde inhoud vast. Je kunt meerdere wijzigingen in één bestand hebben en slechts een deel ervan selecteren met `git add -p`.

`git fetch` haalt commits en remote-tracking refs op zonder je werkbestanden te integreren. `git pull` haalt op én integreert. `git push` publiceert lokale commits.

## Waarom voor informatiebeheer?

Een wijziging in een definitie, URI of SHACL-regel kan gevolgen hebben voor afnemers. Een commit en inhoudelijke toelichting maken die wijziging beter herleidbaar. Git is op zichzelf geen formeel auditlog of vervanging voor governance.
