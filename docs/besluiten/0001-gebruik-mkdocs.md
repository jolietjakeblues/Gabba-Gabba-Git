# 0001 Gebruik MkDocs Material voor de website

Status: aangenomen

## Context

Het naslagwerk bestaat uit Markdown-bestanden in Git. We willen er een website van maken met GitHub Pages. De bron moet leesbaar blijven in diffs en reviews.

## Besluit

We gebruiken MkDocs met het thema Material. Een GitHub Action bouwt de site bij elke merge naar `main`.

## Gevolgen

- Elk hoofdstuk is één Markdown-bestand.
- Een kapotte link laat de build mislukken (`--strict`).
- Voor een wijziging van de site is Python nodig, voor de tekst niet.
- Een alternatief is Jekyll. Dat past bij GitHub Pages zonder Action, maar biedt minder voor navigatie en zoeken.
