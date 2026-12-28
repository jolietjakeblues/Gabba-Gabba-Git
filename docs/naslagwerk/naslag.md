# Naslag

## Spiekbriefje per taak

| Je wilt | Commando |
| --- | --- |
| Een repository starten | `git init` of `git clone <url>` |
| Zien wat er speelt | `git status` |
| Alles klaarzetten voor een commit | `git add .` |
| Een bestand klaarzetten | `git add thesaurus/ambachten.ttl` |
| Vastleggen | `git commit -m "Voeg concept smid toe"` |
| De geschiedenis zien | `git log --oneline` |
| Zien wat je wijzigde | `git diff` |
| Zien wat klaarstaat | `git diff --staged` |
| Zien wie een regel schreef | `git blame bestand.ttl` |
| Een branch maken en openen | `git switch -c naam` |
| Wisselen van branch | `git switch naam` |
| Een branch samenvoegen | `git switch main`, daarna `git merge naam` |
| Een branch opruimen | `git branch -d naam` |
| Wijzigingen ophalen zonder samenvoegen | `git fetch` |
| Ophalen en samenvoegen | `git pull` |
| Delen | `git push` (de eerste keer `git push -u origin naam`) |
| Een versie markeren | `git tag -a v1.0.0 -m "Eerste versie"` |
| Tags delen | `git push origin v1.0.0` |
| Een release maken | `gh release create v1.0.0 --generate-notes` |
| Een pull request openen | `gh pr create` |

## Problemen oplossen

Werk bij elk probleem eerst `git status` na. Daar staat vaak wat je kunt doen.

| Situatie | Oplossing | Let op |
| --- | --- | --- |
| Een bestand terugzetten naar de laatste commit | `git restore bestand.ttl` | Je verliest je niet-vastgelegde wijzigingen |
| Een bestand uit de staging halen | `git restore --staged bestand.ttl` | Het bestand zelf blijft ongewijzigd |
| Het laatste commitbericht verbeteren | `git commit --amend -m "Nieuw bericht"` | Doe dit alleen vóór je pusht |
| Een vergeten bestand toevoegen aan de laatste commit | `git add bestand`, daarna `git commit --amend --no-edit` | Doe dit alleen vóór je pusht |
| Werk even opzij zetten | `git stash`, later `git stash pop` | Het zit in een lijst, niet in je geschiedenis |
| Een commit ongedaan maken die al gedeeld is | `git revert <hash>` | Maakt een nieuwe commit, de geschiedenis blijft intact |
| Een mergeconflict | Open het bestand, kies de juiste tekst, haal de markeringen weg, dan `git add` en `git commit` | Zoek op `<<<<<<<` zodat je geen markering vergeet |
| Een merge afbreken | `git merge --abort` | Je keert terug naar de situatie voor de merge |
| Een bestand dat je niet wilt volgen | Zet het in `.gitignore` | Bestanden die al gevolgd worden, haal je eerst weg met `git rm --cached bestand` |
| Een commit terugvinden na een misser | `git reflog` | Toont ook commits die niet meer op een branch staan |
| Terug naar een eerdere commit, wijzigingen behouden | `git reset --soft <hash>` | Alleen op een lokale branch die je niet deelde |
| Terug naar een eerdere commit, wijzigingen weggooien | `git reset --hard <hash>` | Gevaarlijk. Je verliest werk. Gebruik het alleen als je het zeker weet |

Een regel om te onthouden: wat gedeeld is, schrijf je niet om. Gebruik dan `git revert`. Wat nog alleen op jouw computer staat, mag je corrigeren met `--amend` of `reset`.

### Een fout in een commit die al op GitHub staat

```
git revert c7d2e91
git push
```

```
[main 4b1e8a3] Revert "Raad smeder af, vervangen door smid"
 1 file changed, 2 deletions(-)
```

De hash en de tellingen zijn een voorbeeld.

### Een herstelstap na een gewiste branch

```
git reflog
```

```
7c3e9a1 HEAD@{0}: checkout: moving from main to voeg-molenaar-toe
e5a7c31 HEAD@{1}: commit: Verbeter definitie smid
```

```
git switch -c herstel e5a7c31
```

De branch `herstel` wijst nu weer naar die commit. Het logboek bewaart zijn gegevens een beperkte tijd, dus herstel snel.

## Woordenlijst

Afkortingen, reviewtaal en bestandsextensies staan op [Van repo tot PR](extra/jargon.md).

| Term | Betekenis |
| --- | --- |
| Repository | Een map met bestanden en de volledige geschiedenis ervan |
| Commit | Een vastgelegde stand van je bestanden, met auteur, tijd en bericht |
| Hash | De unieke code van een commit, bijvoorbeeld `3f2a9c1` |
| Staging | De tussenstap waarin je kiest wat in de volgende commit komt |
| Branch | Een eigen lijn van commits om los van `main` te werken |
| Merge | Twee lijnen van werk samenvoegen |
| Conflict | Twee wijzigingen aan dezelfde regel die Git niet zelf kan combineren |
| Remote | Een kopie van de repository op een andere plek, meestal GitHub |
| `origin` | De gebruikelijke naam voor die remote |
| Clone | Een volledige kopie van een repository maken |
| Fork | Je eigen kopie van andermans repository op GitHub |
| Pull request | Een voorstel om een branch samen te voegen, met ruimte voor review |
| Review | De beoordeling van een voorstel door een collega |
| Issue | Een melding, vraag of taak op GitHub |
| Tag | Een vaste naam voor een commit, bijvoorbeeld `v1.0.0` |
| Release | Een tag met een pagina en bijlagen op GitHub |
| Action | Een automatische taak op GitHub, zoals een validatie |
| Workflow | Het bestand dat zo'n taak beschrijft, in `.github/workflows/` |
| Hook | Een script dat Git zelf start, bijvoorbeeld vóór een commit |
| Pages | De gratis websitedienst van GitHub |
| CODEOWNERS | Een bestand dat bepaalt wie wijzigingen in welke map moet goedkeuren |
| SKOS | Het W3C-model voor thesauri |
| Turtle | Een leesbare notatie voor RDF |
| TriG | Turtle met ondersteuning voor named graphs |
| SHACL | Een taal om regels voor RDF-data vast te leggen en te controleren |
| ReSpec | Een hulpmiddel voor technische specificaties in HTML |
| ETL | Gegevens ophalen, omzetten en laden |
| ADR | Een kort besluitdocument met context, keuze en gevolgen |

## Bronnen

- Git, documentatie en het boek Pro Git: [git-scm.com/doc](https://git-scm.com/doc)
- GitHub Docs: [docs.github.com](https://docs.github.com)
- GitHub CLI: [cli.github.com/manual](https://cli.github.com/manual)
- GitHub Pages: [docs.github.com/pages](https://docs.github.com/pages)
- RDF 1.1 Turtle: [w3.org/TR/turtle](https://www.w3.org/TR/turtle/)
- RDF 1.1 TriG: [w3.org/TR/trig](https://www.w3.org/TR/trig/)
- SKOS Reference: [w3.org/TR/skos-reference](https://www.w3.org/TR/skos-reference/)
- SHACL: [w3.org/TR/shacl](https://www.w3.org/TR/shacl/)
- SPARQL 1.1 Query: [w3.org/TR/sparql11-query](https://www.w3.org/TR/sparql11-query/)
- ReSpec: [respec.org/docs](https://respec.org/docs/)
- Apache Jena: [jena.apache.org](https://jena.apache.org)
- pySHACL: [github.com/RDFLib/pySHACL](https://github.com/RDFLib/pySHACL)
- rdflib: [rdflib.readthedocs.io](https://rdflib.readthedocs.io)
- Zensical: [zensical.org](https://zensical.org)
- Keep a Changelog: [keepachangelog.com](https://keepachangelog.com)
- Citation File Format: [citation-file-format.github.io](https://citation-file-format.github.io/)

De commando's en uitvoer in dit naslagwerk zijn voorbeelden. Hashes, tijden en meldingen verschillen per versie en per computer.
