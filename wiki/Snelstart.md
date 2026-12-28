# Snelstart

In tien minuten van niets naar je eerste commit.

## 1. Stel Git in

```
git config --global user.name "Voornaam Achternaam"
git config --global user.email "voornaam@example.org"
git config --global init.defaultBranch main
```

## 2. Maak een repository

```
mkdir erfgoedlab
cd erfgoedlab
git init
```

## 3. Leg je eerste bestand vast

```
git add README.md
git commit -m "Voeg README toe"
```

## 4. Bekijk wat je deed

```
git log --oneline
git status
```

## 5. Werk op een branch

```
git switch -c voeg-concept-toe
# bewerk een bestand
git add thesaurus/ambachten.ttl
git commit -m "Voeg concept smid toe"
```

## 6. Deel het

```
git push -u origin voeg-concept-toe
```

Open daarna op GitHub een pull request.

## Verder

Lees de uitgebreide uitleg in [Basis](https://jolietjakeblues.github.io/Gabba-Gabba-Git/basis/) en [Dagelijkse workflow](https://jolietjakeblues.github.io/Gabba-Gabba-Git/workflow/).
