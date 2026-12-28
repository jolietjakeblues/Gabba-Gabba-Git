# Ik heb iets verkeerd gedaan, wat nu?

Begin altijd met `git status`. Daar staat vaak wat je kunt doen. Kies dan hieronder wat bij jouw situatie past.

```mermaid
flowchart TD
    A["Wat is er gebeurd?"] --> B{"Is het al<br/>vastgelegd (commit)?"}
    B -->|Nee| C{"Staat het in<br/>het staging area?"}
    C -->|Ja| D["git restore --staged bestand"]
    C -->|Nee| E["git restore bestand<br/>(je wijzigingen zijn weg)"]
    B -->|Ja| F{"Is het al<br/>gepusht?"}
    F -->|Nee| G{"Alleen het bericht<br/>of een bestand vergeten?"}
    G -->|Ja| H["git commit --amend"]
    G -->|Nee| I["git reset --soft HEAD~1"]
    F -->|Ja| J["git revert hash"]
```

## Dezelfde keuzes als tabel

| Situatie | Commando | Let op |
| --- | --- | --- |
| Wijziging nog niet gestaged, wil terug | `git restore bestand` | De wijziging is weg |
| Wel gestaged, wil niet mee | `git restore --staged bestand` | Je werk blijft staan |
| Verkeerd commitbericht, nog niet gepusht | `git commit --amend -m "Nieuw bericht"` | Alleen voor je pusht |
| Bestand vergeten in laatste commit | `git add bestand`, dan `git commit --amend --no-edit` | Alleen voor je pusht |
| Laatste commit ongedaan, werk behouden | `git reset --soft HEAD~1` | Alleen voor je pusht |
| Commit is al gepusht | `git revert <hash>` | Maakt een nieuwe commit, de geschiedenis blijft |
| Merge loopt vast door een conflict | `git merge --abort` | Je staat weer voor de merge |
| Per ongeluk een branch verwijderd | `git reflog`, dan `git switch -c herstel <hash>` | Werkt een beperkte tijd |
| Per ongeluk op `main` gewerkt, nog niet gecommit | `git switch -c nieuwe-branch` | Je wijzigingen gaan mee |
| Per ongeluk op `main` gecommit, nog niet gepusht | `git branch nieuwe-branch`, dan `git reset --hard origin/main` | Controleer eerst met `git log` dat de commit op de nieuwe branch staat |

## Waarschuwing over `reset --hard`

`git reset --hard` gooit alle niet-vastgelegde wijzigingen weg. Gebruik het alleen als je zeker weet dat je ze niet meer nodig hebt. Twijfel je? Maak eerst een branch als reservekopie met `git branch reserve`.
