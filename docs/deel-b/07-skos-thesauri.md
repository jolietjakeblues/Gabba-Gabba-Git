# 7 SKOS-thesauri

## Doel

Na dit hoofdstuk beheer je een SKOS-thesaurus als Turtle-bestand in Git. Je laat conceptwijzigingen reviewen, raadt concepten af zonder URI's te breken en publiceert genummerde versies.

## Uitleg

Een SKOS-thesaurus in Turtle is tekst. Elk concept is een blok met een eigen URI. Git laat per wijziging zien welke labels, definities en relaties zijn veranderd.

Drie uitgangspunten:

- **De URI is stabiel.** Een label verandert, de URI niet.
- **Gebruikte concepten verwijder je niet.** Je markeert ze als afgeraden en wijst naar een vervanger.
- **Elke wijziging heeft een reden.** Die staat in het commitbericht of in de pull request.

Zo ziet een inhoudelijke wijziging eruit in een diff:

| Wijziging | Wat je in de diff ziet |
| --- | --- |
| Nieuw concept | Alleen `+`-regels |
| Label of definitie aangepast | Een `-`-regel en een `+`-regel voor dezelfde eigenschap |
| Plek in de hiërarchie gewijzigd | Een `skos:broader`-regel erbij of weg |
| Concepten samengevoegd | Het oude concept krijgt `owl:deprecated` en `dct:isReplacedBy` |
| Concept verwijderd | Alleen `-`-regels. Doe dit niet bij gebruikte concepten |

## Voorbeeldcommando's

### Een hiërarchie toevoegen

Voeg onderaan `thesaurus/ambachten.ttl` een overkoepelend concept toe:

```turtle

ex:houtbewerking a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:topConceptOf ex:schema ;
    skos:prefLabel "houtbewerking"@nl .
```

Voeg bij `ex:timmerman` een regel toe:

```turtle
    skos:broader ex:houtbewerking ;
```

De diff van de wijziging aan `ex:timmerman`, ingekort tot de relevante regels:

```
 ex:timmerman a skos:Concept ;
     skos:inScheme ex:schema ;
+    skos:broader ex:houtbewerking ;
     skos:prefLabel "timmerman"@nl ;
     skos:altLabel "houtbewerker"@nl .
```

Leg `skos:broader` vast, of `skos:broader` en `skos:narrower` allebei? Kies één lijn en schrijf die op als besluit (hoofdstuk 12). Anders wisselt het per medewerker.

### Een concept afraden

Stel dat `ex:smeder` en `ex:smid` hetzelfde bedoelen. Voeg bovenaan de prefixen toe:

```turtle
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix dct: <http://purl.org/dc/terms/> .
```

Markeer het oude concept:

```turtle
ex:smeder a skos:Concept ;
    owl:deprecated true ;
    dct:isReplacedBy ex:smid ;
    skos:prefLabel "smeder"@nl ;
    skos:changeNote "Samengevoegd met smid."@nl .
```

Breng het oude label over als altLabel bij `ex:smid` en commit op een eigen branch:

```
git switch -c voeg-smeder-samen-met-smid
git commit -am "Raad smeder af, vervangen door smid"
```

Met een query vind je alle afgeraden concepten en hun vervanger. Zo kunnen gebruikers van je thesaurus hun koppelingen bijwerken:

```sparql
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX dct: <http://purl.org/dc/terms/>

SELECT ?oud ?nieuw
WHERE {
  ?oud owl:deprecated true ;
       dct:isReplacedBy ?nieuw .
}
```

### Een versie publiceren met een tag

Een tag is een vaste naam voor een commit. Daarmee zeg je: dit is versie 0.1.0.

```
git tag -a v0.1.0 -m "Eerste publicatie van de thesaurus Ambachten"
git tag
git push origin v0.1.0
```

```
v0.1.0
...
To https://github.com/organisatie/erfgoedlab.git
 * [new tag]         v0.1.0 -> v0.1.0
```

Later vergelijk je twee versies:

```
git diff v0.1.0 v0.2.0 --stat
```

```
 thesaurus/ambachten.ttl | 18 ++++++++++++++++--
 1 file changed, 16 insertions(+), 2 deletions(-)
```

Een voorstel voor versienummers:

| Nummer | Verandert als | Voorbeeld |
| --- | --- | --- |
| Groot (`1.0.0` naar `2.0.0`) | Concepten vervallen of krijgen een andere betekenis | Samenvoegen van twee concepten |
| Middel (`1.0.0` naar `1.1.0`) | Concepten komen erbij of krijgen een nieuwe relatie | Nieuw concept `molenaar` |
| Klein (`1.0.0` naar `1.0.1`) | Correcties zonder gevolgen voor gebruikers | Spelfout in een label |

Dit is een voorstel. Leg jullie eigen afspraak vast in een besluit.

## Praktijkvoorbeeld: werken met een beheertool

Beheer je de thesaurus in een tool, bijvoorbeeld PoolParty? Dan blijft Git de plek voor geschiedenis, review en publicatie. De tool blijft de plek waar redacteuren werken.

| Stap | Wie | Wat |
| --- | --- | --- |
| 1 | Redacteur | Wijzigt de thesaurus in de tool |
| 2 | Redacteur | Exporteert naar Turtle met vaste instellingen, naar `thesaurus/ambachten.ttl` |
| 3 | Redacteur | Bekijkt `git diff --stat` en `git diff` |
| 4 | Redacteur | Commit op een branch en opent een pull request |
| 5 | Eindredacteur | Reviewt de inhoudelijke wijzigingen |
| 6 | Eindredacteur | Merget en tagt een nieuwe versie |

Is de diff vol met wijzigingen die je niet hebt gemaakt, dan schrijft de export de triples anders weg. Zet die export dan door dezelfde tool, zodat de volgorde altijd gelijk is: `riot --output=turtle thesaurus/ambachten.ttl`. Zie ook hoofdstuk 3 en 8.

## Oefening

1. Maak een branch `hierarchie-houtbewerking`. Voeg `ex:houtbewerking` toe en geef `ex:timmerman` een `skos:broader`.
2. Maak een branch `voeg-smeder-samen-met-smid`. Voeg `ex:smeder` toe en raad het af met `dct:isReplacedBy ex:smid`.
3. Merge beide branches in `main`.
4. Voer de query voor afgeraden concepten uit.
5. Tag `v0.1.0` en push de tag.

Verwachte uitkomst van de query:

```
---------------------------------------------------------------------------------
| oud                                     | nieuw                                |
=================================================================================
| <https://example.org/ambachten/smeder>  | <https://example.org/ambachten/smid> |
---------------------------------------------------------------------------------
```

De opmaak verschilt per versie van Jena. Belangrijk is de rij: `smeder` wordt vervangen door `smid`.

Controlevraag: waarom verwijder je `ex:smeder` niet gewoon?

Antwoord: andere datasets kunnen naar de URI van `smeder` verwijzen. Verwijder je het concept, dan breken die verwijzingen. Met `owl:deprecated` en `dct:isReplacedBy` blijft de URI bestaan en wijst hij naar de vervanger.
