# Wijzigingen herstellen

Controleer altijd eerst `git status` en `git diff`.

| Commando | Gevolg |
|---|---|
| `git restore --staged examples/materialen.ttl` | Haalt een bestand uit staging, behoudt werkbestand |
| `git restore examples/materialen.ttl` | Overschrijft niet-gestagede wijzigingen vanuit de index |
| `git revert HEAD` | Maakt een nieuwe commit die de laatste commit omkeert |
| `git stash push -u` | Parkeert wijzigingen inclusief niet-gevolgde bestanden tijdelijk |
| `git stash pop` | Past de laatst geparkeerde wijzigingen toe; conflicten zijn mogelijk |

Let op: restore kan niet-vastgelegde wijzigingen definitief verwijderen. Gebruik voor gedeelde geschiedenis bij voorkeur revert. Vermijd force push en reset --hard in beginnersoefeningen.

```bash
git log --oneline --graph --all
```

Hiermee bekijk je de geschiedenis voordat je beslist wat je herstelt.
