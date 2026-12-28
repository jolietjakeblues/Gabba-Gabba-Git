# 0001 Gebruik Zensical voor de website

Status: aangenomen

## Context

De handleiding bestaat uit Markdown-bestanden in Git. We willen er een website van maken met GitHub Pages. De bron moet leesbaar blijven in diffs en reviews.

## Besluit

We gebruiken Zensical. Een GitHub Action bouwt de site bij elke push naar `main` en publiceert hem met GitHub Pages.

## Gevolgen

- Elk hoofdstuk is één Markdown-bestand.
- De navigatie staat in `zensical.toml`.
- Voor een wijziging van de site is Python nodig, voor de tekst niet.
- Alternatieven zijn MkDocs Material en Jekyll. Beide zijn bruikbaar met dezelfde Markdown-bestanden.
