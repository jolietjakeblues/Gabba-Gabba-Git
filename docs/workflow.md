# De dagelijkse Git-workflow

## Een repository ophalen

```bash
git clone https://github.com/jolietjakeblues/Gabba-Gabba-Git.git
cd Gabba-Gabba-Git
```

Voor een nieuw lokaal project gebruik je `git init` in een lege projectmap. Dat maakt nog geen GitHub-repository.

## Wijzigingen bekijken en vastleggen

Pas een definitie in `examples/materialen.ttl` aan in je editor.

```bash
git status
git diff
git add examples/materialen.ttl
git diff --staged
git commit -m "Definitie van baksteen verduidelijkt"
```

Verwachte uitvoer van `git status` na staging (verkort):

```text
Changes to be committed:
  modified: examples/materialen.ttl
```

Een goede commit behandelt één logisch onderwerp. Leg in de boodschap vast wat en eventueel waarom je iets wijzigt.

## Synchroniseren

```bash
git fetch
git pull --ff-only
git push
```

Gebruik push alleen als je schrijfrechten hebt. Als fast-forward niet mogelijk is, stopt `pull --ff-only`. Onderzoek dan de afwijkende geschiedenis voordat je verdergaat.

In VS Code kun je via Source Control de diff bekijken, bestanden stagen en committen. Fetch en Push vind je in het menu met drie puntjes.
