# 10 ReSpec-documentatie

## Doel

Na dit hoofdstuk schrijf je een ReSpec-specificatie, beheer je die met Git en publiceer je hem met GitHub Pages. Lezers kunnen feedback geven via issues.

## Uitleg

ReSpec is een JavaScript-bibliotheek. Je schrijft een gewoon HTML-bestand en ReSpec maakt er in de browser een volledige specificatie van, met inhoudsopgave, kopregel, termverwijzingen en literatuurlijst. Het is de vorm die het W3C voor zijn specificaties gebruikt.

Waarom onder versiebeheer?

- Elke wijziging in de tekst staat in de geschiedenis.
- Een collega reviewt de tekst in een pull request.
- Lezers melden fouten als issue.
- Elke merge publiceert automatisch een nieuwe versie.

| Taak | Hoe |
| --- | --- |
| Tekst schrijven | Bewerk `docs/index.html` op een branch |
| Resultaat bekijken | Open het bestand in de browser of start een lokale server |
| Reviewen | Pull request met een diff van de tekst |
| Publiceren | GitHub Pages vanuit de map `docs/` |
| Feedback ontvangen | GitHub-issues, aangeboden via de links in de kop |

## Voorbeeldcommando's

### Een minimale specificatie

Maak `docs/index.html`:

```html
<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <title>Ambachtenvocabulaire</title>
  <script src="https://www.w3.org/Tools/respec/respec-w3c" class="remove" defer></script>
  <script class="remove">
    var respecConfig = {
      specStatus: "unofficial",
      shortName: "ambachten",
      editors: [{ name: "Voornaam Achternaam" }],
      github: "organisatie/erfgoedlab"
    };
  </script>
</head>
<body>
  <section id="abstract">
    <p>Deze specificatie beschrijft de thesaurus Ambachten.</p>
  </section>

  <section id="sotd">
    <p>Dit is een werkversie. Geef feedback via GitHub.</p>
  </section>

  <section>
    <h2>Inleiding</h2>
    <p>De thesaurus bevat ambachten en beroepen uit het erfgoedveld.</p>
  </section>

  <section>
    <h2>Voorbeeld</h2>
    <pre class="example" title="Een concept">
ex:smid a skos:Concept ;
    skos:prefLabel "smid"@nl .
    </pre>
  </section>
</body>
</html>
```

De instelling `github` zorgt dat ReSpec in de kop links toont naar de pull requests en issues van je repository.

### Lokaal bekijken

Open het bestand in je browser, of start een kleine webserver:

```
python -m http.server 8000 --directory docs
```

```
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
```

Ga naar `http://localhost:8000`. Stop de server met Ctrl+C.

### Publiceren met GitHub Pages

Zet de specificatie op GitHub:

```
git switch -c spec-eerste-versie
git add docs/index.html
git commit -m "Voeg eerste versie van de specificatie toe"
git push -u origin spec-eerste-versie
```

Merge de pull request. Zet daarna Pages aan:

1. Ga op GitHub naar Settings, Pages.
2. Kies bij Source: Deploy from a branch.
3. Kies branch `main` en map `/docs`. Klik op Save.
4. Wacht ongeveer een minuut. Bovenaan de pagina verschijnt de link.

De link heeft deze vorm:

```
https://organisatie.github.io/erfgoedlab/
```

Vanaf nu publiceert elke merge naar `main` een nieuwe versie.

### Een statische versie maken

ReSpec werkt in de browser. Wil je een vaste HTML-versie voor een archief of een pdf? Gebruik dan de opdrachtregel. Dit heeft Node.js nodig.

```
npx respec --src docs/index.html --out public/index.html
```

Controleer de opties met `npx respec --help`.

### Leesbare diffs van tekst in HTML

HTML-tekst is een lange regel per alinea. Daardoor toont `git diff` de hele alinea als gewijzigd. Twee gewoontes helpen:

- Schrijf één zin per regel. Dan wijzigt een correctie één regel.
- Bekijk wijzigingen per woord met `git diff --word-diff`.

ReSpec kan ook Markdown verwerken. Zet dan `format: "markdown"` in `respecConfig`. Je schrijft dan de lopende tekst in Markdown, wat in diffs rustiger leest.

## Praktijkvoorbeeld: specificatie en data samen

Zet de specificatie in dezelfde repository als de ontologie en de thesaurus. Dan veranderen model en tekst in dezelfde pull request.

- Wijzig je een klasse in `ontologie/ambacht-ontologie.ttl`? Pas dan ook de beschrijving in `docs/index.html` aan.
- Zet "Specificatie bijgewerkt" op de checklist van je pull request-sjabloon (hoofdstuk 13).
- Tag een versie van specificatie en ontologie samen, bijvoorbeeld `v0.2.0`. Zo verwijst elke gepubliceerde tekst naar het model dat erbij hoort.

Lezers die iets missen of fout vinden, openen via de link in de kop direct een issue. Jij beantwoordt het met een branch en een pull request die `Closes #nummer` bevat.

## Oefening

1. Maak `docs/index.html` met de inhoud hierboven. Pas de editor aan.
2. Start de lokale server en bekijk de pagina.
3. Commit op een branch, push en merge via een pull request.
4. Zet GitHub Pages aan op `main` en `/docs`.
5. Open de gepubliceerde link. Wijzig daarna de abstract op een nieuwe branch, merge en kijk of de pagina na ongeveer een minuut is bijgewerkt.

Verwacht resultaat: een pagina met de titel Ambachtenvocabulaire, een inhoudsopgave en bovenaan links voor feedback via GitHub.

Controlevraag: waarom kies je de map `docs/` voor Pages?

Antwoord: GitHub Pages kan publiceren vanuit de hoofdmap of de map `docs/` van een branch. Met `docs/` houd je de specificatie naast de data in dezelfde repository, zonder dat de rest van de bestanden op de website komt.
