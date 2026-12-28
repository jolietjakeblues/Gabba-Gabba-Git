# 5 Samenwerken op GitHub

## Doel

Na dit hoofdstuk staat je repository op GitHub. Je werkt samen met pull requests, reviews en issues, en je weet hoe je inlogt vanaf je computer.

## Uitleg

Git werkt lokaal. GitHub is de gedeelde plek. Een gekoppelde repository op GitHub heet een **remote**. De standaardnaam is `origin`.

Lokaal en remote lopen niet vanzelf gelijk. Jij bepaalt wanneer je synchroniseert.

| Commando | Richting | Wat het doet |
| --- | --- | --- |
| `git push` | Lokaal naar remote | Uploadt jouw commits |
| `git fetch` | Remote naar lokaal | Haalt wijzigingen op, zonder ze toe te passen |
| `git merge` | Binnen lokaal | Voegt opgehaalde wijzigingen samen met je branch |
| `git pull` | Remote naar lokaal | `fetch` en `merge` in één stap |

GitHub voegt samenwerking toe aan Git:

| Begrip | Wat is het | Waarvoor gebruik je het |
| --- | --- | --- |
| Repository | Een project met bestanden en geschiedenis | Alles wat bij het project hoort op één plek |
| Pull request (PR) | Een voorstel om een branch samen te voegen | Bespreken en reviewen vóór de merge |
| Review | Een collega leest je wijzigingen en reageert | Fouten vangen, kennis delen |
| Issue | Een taak, melding of vraag bij de repository | Werk bijhouden en bespreken |
| Fork | Jouw eigen kopie van andermans repository | Wijzigen voorstellen zonder schrijfrechten |
| Actions | Geautomatiseerde taken bij een push of PR | Controles draaien (hoofdstuk 9 en 13) |
| Release | Een gelabelde versie van je project | Een vaste versie aanbieden (hoofdstuk 13) |
| Organization | Een gedeeld account voor een team | Rechten en repositories beheren |

## Voorbeeldcommando's

### Een repository koppelen aan GitHub

Maak op github.com een nieuwe, lege repository `erfgoedlab`. Vink geen README of `.gitignore` aan. Die heb je al.

```
git remote add origin https://github.com/organisatie/erfgoedlab.git
git remote -v
git push -u origin main
```

```
origin	https://github.com/organisatie/erfgoedlab.git (fetch)
origin	https://github.com/organisatie/erfgoedlab.git (push)
Enumerating objects: 24, done.
Counting objects: 100% (24/24), done.
Delta compression using up to 8 threads
Compressing objects: 100% (18/18), done.
Writing objects: 100% (24/24), 3.10 KiB | 3.10 MiB/s, done.
Total 24 (delta 5), reused 0 (delta 0), pack-reused 0
To https://github.com/organisatie/erfgoedlab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

De optie `-u` onthoudt de koppeling. Daarna werkt `git push` en `git pull` zonder extra woorden.

### Wijzigingen van anderen ophalen

Een collega heeft iets op `main` gezet. Kijk eerst wat er is, zonder je werkmap te veranderen:

```
git fetch
git status
```

```
From https://github.com/organisatie/erfgoedlab
   7c3e9a1..b81d2f0  main       -> origin/main
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

Haal ze binnen:

```
git pull
```

```
Updating 7c3e9a1..b81d2f0
Fast-forward
 thesaurus/ambachten.ttl | 4 ++++
 1 file changed, 4 insertions(+)
```

Push je terwijl de remote nieuwer is, dan weigert Git dat:

```
To https://github.com/organisatie/erfgoedlab.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/organisatie/erfgoedlab.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. ...
```

De oplossing: eerst `git pull`, eventuele conflicten oplossen (hoofdstuk 4), dan opnieuw `git push`.

### Een pull request maken

```
git switch -c voeg-molenaar-toe
# wijzig, dan:
git commit -am "Voeg concept molenaar toe"
git push -u origin voeg-molenaar-toe
```

GitHub toont in de uitvoer een link om de pull request te openen:

```
remote: Create a pull request for 'voeg-molenaar-toe' on GitHub by visiting:
remote:      https://github.com/organisatie/erfgoedlab/pull/new/voeg-molenaar-toe
```

Open de link en vul de beschrijving in. Een bruikbare beschrijving:

```markdown
## Wat verandert er
Voegt het concept molenaar toe aan de thesaurus Ambachten.

## Waarom
Het concept ontbreekt, zie #12.

Closes #12
```

`Closes #12` sluit issue 12 automatisch als de pull request is samengevoegd.

Daarna gaat het zo:

1. Een collega opent de tab Files changed en leest de diff.
2. De collega reageert per regel, stelt een wijziging voor, keurt goed of vraagt wijzigingen.
3. Jij past aan met nieuwe commits op dezelfde branch. Die komen vanzelf in de pull request.
4. Na akkoord kies je een merge-methode en klik je op Merge.

| Methode | Resultaat | Wanneer |
| --- | --- | --- |
| Merge commit | Alle commits blijven, plus een merge commit | Je wilt elke stap bewaren |
| Squash and merge | De hele branch wordt één commit | Kleine wijzigingen, schone geschiedenis |
| Rebase and merge | Commits worden achteraan `main` gezet | Je wilt een rechte lijn zonder merge commit |

Kies als team één methode. Dat houdt de geschiedenis leesbaar.

Ruim daarna op:

```
git switch main
git pull
git branch -d voeg-molenaar-toe
git push origin --delete voeg-molenaar-toe
```

De laatste regel verwijdert de branch op GitHub. De knop Delete branch in de pull request doet hetzelfde.

### Met de GitHub CLI

Heb je de opdrachtregeltool `gh` geïnstalleerd? Dan kun je een pull request vanuit de terminal maken.

```
gh pr create --fill
gh pr list
```

`--fill` gebruikt je commitbericht als titel en beschrijving.

### Werken met een fork

Je hebt geen schrijfrechten op de repository? Dan werk je via een fork.

1. Klik op GitHub op Fork. Je krijgt een kopie onder jouw account.
2. Clone jouw fork.
3. Werk op een branch en push naar jouw fork.
4. Open een pull request richting de originele repository.

Houd je fork bij met het origineel:

```
git remote add upstream https://github.com/origineel/erfgoedlab.git
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

`origin` is jouw fork. `upstream` is het origineel.

### Inloggen vanaf je computer

GitHub accepteert voor `git push` over HTTPS geen wachtwoord meer. Je hebt twee keuzes.

- Een personal access token. Je gebruikt die in plaats van je wachtwoord.
- Een SSH-sleutel. Je koppelt die één keer aan je account.

Voor SSH:

```
ssh-keygen -t ed25519 -C "voornaam@example.org"
```

Kopieer de inhoud van het bestand `~/.ssh/id_ed25519.pub` naar GitHub, onder Settings, SSH and GPG keys. Test daarna de verbinding:

```
ssh -T git@github.com
```

```
Hi gebruikersnaam! You've successfully authenticated, but GitHub does not provide shell access.
```

Gebruik daarna de SSH-vorm van de remote: `git@github.com:organisatie/erfgoedlab.git`.

## Praktijkvoorbeeld: een thesauruswijziging reviewen

Je collega wil de definitie van `schilder` aanpassen. Jij bent reviewer.

1. Open de pull request en ga naar Files changed.
2. Klik op het plusje naast regel 10 en kies Add a suggestion.
3. Pas de tekst in het blok aan. De auteur kan jouw voorstel met één klik overnemen.

Een suggestie in een reviewcommentaar ziet er zo uit:

````markdown
```suggestion
    skos:definition "Persoon die oppervlakken beschildert of verft."@nl .
```
````

Goede reviewvragen bij een thesaurus:

- Is de definitie helder en eenduidig?
- Staat het concept op de goede plek in de hiërarchie?
- Bestaat er al een concept met dezelfde betekenis?
- Zijn de labels in de juiste taal gemarkeerd?

## Oefening

1. Maak op GitHub een lege repository en koppel je lokale `erfgoedlab`. Push `main`.
2. Maak een branch `voeg-molenaar-toe`, voeg een concept toe en push de branch.
3. Open een pull request en schrijf een beschrijving met `Closes #1`. Maak eerst op GitHub een issue, zodat issue 1 bestaat.
4. Merge de pull request met Squash and merge.
5. Haal de wijziging binnen en ruim de branch op.

Werk je met een collega? Laat die de pull request reviewen met een suggestie.

Verwachte uitvoer van `git status` na stap 5:

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Controlevraag: wat gebeurt er met issue 1 als je de pull request merget?

Antwoord: GitHub sluit het issue automatisch, omdat de beschrijving `Closes #1` bevat.
