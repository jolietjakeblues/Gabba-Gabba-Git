# Git met knoppen

Je hebt de terminal niet nodig. Dezelfde stappen werken in GitHub Desktop en in Visual Studio Code. De knoppen heten per versie soms iets anders. De principes blijven gelijk.

| Wat je wilt | Terminal | GitHub Desktop | VS Code |
| --- | --- | --- | --- |
| Repository ophalen | `git clone` | File, Clone repository | Source Control, Clone Repository |
| Zien wat er veranderd is | `git status`, `git diff` | Tabblad Changes | Source Control, klik op een bestand |
| Kiezen wat mee mag | `git add` | Vinkje bij het bestand | Plusteken bij het bestand |
| Vastleggen | `git commit -m` | Summary invullen, Commit to main | Bericht invullen, Commit |
| Branch maken | `git switch -c` | Current Branch, New Branch | Statusbalk onderaan, Create new branch |
| Delen | `git push` | Push origin | Sync Changes |
| Ophalen | `git pull` | Fetch origin, dan Pull origin | Sync Changes |
| Pull request openen | Op GitHub | Create Pull Request | Extensie GitHub Pull Requests, of op GitHub |
| Geschiedenis bekijken | `git log` | Tabblad History | Timeline of een extensie voor de Git-grafiek |

## Een conflict oplossen met knoppen

VS Code toont bij een conflict boven elk conflict drie keuzes:

- **Accept Current Change** neemt jouw kant.
- **Accept Incoming Change** neemt de andere kant.
- **Accept Both Changes** neemt beide. Je moet daarna zelf nalopen of het nog geldig Turtle is.

Controleer na het oplossen altijd of het bestand te lezen is. Zie de [oefening over een mergeconflict](../oefeningen/mergeconflict-in-turtle.md).

GitHub Desktop opent bij een conflict je editor. Je lost het daar op en keert terug naar GitHub Desktop om de merge vast te leggen.

## Wat de knoppen niet doen

- Ze controleren je Turtle niet. Draai de syntaxiscontrole apart, of laat de automatische controle op GitHub dat doen.
- Ze vervangen geen begrip van de vier plekken (werkmap, staging, lokale repository, remote). Lees eerst [Basis](../../basis.md).
