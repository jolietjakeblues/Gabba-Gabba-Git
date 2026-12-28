# Branches en pull requests

Een branch is een verwijzing naar een commit die opschuift wanneer je nieuwe commits maakt. Je kunt wijzigingen voorbereiden zonder meteen main aan te passen.

```bash
git switch main
git pull --ff-only
git switch -c wijziging-baksteen
# Bewerk examples/materialen.ttl
git add examples/materialen.ttl
git commit -m "Definitie baksteen verduidelijkt"
git push -u origin wijziging-baksteen
```

Open op GitHub een pull request naar main. Beschrijf de aanleiding, semantische gevolgen, controles en eventuele impact op afnemers. Laat een collega beoordelen of de inhoud klopt. Merge pas na akkoord en succesvolle controles.

Na een merge via GitHub:

```bash
git switch main
git pull --ff-only
git branch -d wijziging-baksteen
```

Bij squash merge kan `-d` weigeren; controleer dan eerst of de wijziging daadwerkelijk is opgenomen.

## Conflicten

Een conflict ontstaat bijvoorbeeld wanneer twee mensen dezelfde definitie anders aanpassen. Bekijk `git status`, bespreek de gewenste betekenis, verwijder de conflictmarkeringen en controleer het RDF-bestand opnieuw. Selecteer de oplossing met `git add` en rond de merge af met `git commit` als je lokaal aan het mergen bent. Met `git merge --abort` kun je een lopende merge doorgaans afbreken.
