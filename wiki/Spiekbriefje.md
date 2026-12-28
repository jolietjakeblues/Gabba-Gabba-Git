# Spiekbriefje

| Je wilt | Commando |
| --- | --- |
| Een repository starten | `git init` of `git clone <url>` |
| Zien wat er speelt | `git status` |
| Alles klaarzetten | `git add .` |
| Eén bestand klaarzetten | `git add bestand` |
| Vastleggen | `git commit -m "bericht"` |
| Geschiedenis zien | `git log --oneline` |
| Wijzigingen zien | `git diff` |
| Wat klaarstaat zien | `git diff --staged` |
| Wie schreef een regel | `git blame bestand` |
| Branch maken en openen | `git switch -c naam` |
| Van branch wisselen | `git switch naam` |
| Branch samenvoegen | `git switch main`, dan `git merge naam` |
| Ophalen zonder samenvoegen | `git fetch` |
| Ophalen en samenvoegen | `git pull` |
| Delen | `git push` |
| Versie markeren | `git tag -a v1.0.0 -m "Eerste versie"` |
| Wijziging uit staging halen | `git restore --staged bestand` |
| Wijziging terugdraaien | `git restore bestand` |
| Laatste bericht verbeteren | `git commit --amend` (alleen voor je pusht) |
| Een gedeelde commit ongedaan maken | `git revert <hash>` |
| Merge afbreken | `git merge --abort` |

Meer: [Cheatsheet op de website](https://jolietjakeblues.github.io/Gabba-Gabba-Git/cheatsheet/) en [Ik heb iets verkeerd gedaan](https://jolietjakeblues.github.io/Gabba-Gabba-Git/naslagwerk/extra/wat-nu/).
