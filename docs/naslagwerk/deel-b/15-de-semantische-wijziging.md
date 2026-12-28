# 15 De semantische wijziging

Een collega stelt voor om "hoefsmid" een eigen plek in de thesaurus te geven. Je past de thesaurus aan. De volgende ochtend belt een collectiebeheerder.

> "Gisteren vond ik die gereedschapskist nog als ik op hoefsmid zocht. Nu niet meer. Hebben jullie iets aan mijn registratie veranderd?"

Je kijkt in Git. Aan de registratie is al maanden niets veranderd.

Hoe kan die kist dan uit het zoekresultaat verdwijnen?

## Doel

Na dit hoofdstuk kun je uitleggen wanneer je een concept zijn URI laat houden, wanneer je een nieuw concept toevoegt en wat die keuze betekent voor bestaande registraties. Je legt je besluit vast in een pull request en schrijft een bericht voor afnemers.

## Wat staat er eigenlijk?

Open in [erfgoedlab](https://github.com/jolietjakeblues/erfgoedlab) het bestand `thesaurus/ambachten.ttl`.

```turtle
ex:smid a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "smid"@nl ;
    skos:altLabel "hoefsmid"@nl ;
    skos:definition "Ambachtsman die metaal verhit en bewerkt."@nl ;
    skos:broader ex:metaalbewerker .
```

"Smid" en "hoefsmid" zijn hier twee aanduidingen voor hetzelfde concept. Wie een voorwerp registreert, kan met deze thesaurus geen onderscheid maken tussen een smid in het algemeen en een hoefsmid in het bijzonder.

In `data/objecten.trig` staat de gereedschapskist. Dit zijn de relevante regels uit de named graph.

```turtle
ex:object-1 a ex:Voorwerp ;
    dct:title "Smidse gereedschapskist"@nl ;
    ex:vervaardigdDoor ex:smid .
```

Stel dat de registrator destijds "hoefsmid" intypte en de voorgestelde term aanklikte. De applicatie sloeg alleen de URI van `ex:smid` op. Had de registrator "smid" ingetypt, dan had er precies hetzelfde gestaan.

**Kun je aan de URI zien welk woord de registrator koos?**

Nee. En zelfs als je dat woord terugvindt in een logbestand, wil je nog weten op welke bron de registrator zich baseerde.

## Welk besluit neem je?

De redactie wil voortaan kunnen vastleggen dat iemand paarden beslaat. Ze wil ook een smid kunnen registreren van wie de specialisatie onbekend is.

Probeer eerst deze vraag te beantwoorden. Moet je na de wijziging nog steeds alles wat je terecht een smid noemde, een smid kunnen noemen?

Ja. Een smid die uitsluitend sierhekken maakt, blijft een smid. Als je de definitie van `ex:smid` verandert in "Smid die paarden beslaat", valt diezelfde maker er ineens buiten.

| Voorstel | Besluit in deze thesaurus | Gevolg voor bestaande registraties |
| --- | --- | --- |
| Een spelfout in de definitie herstellen | Behoud de URI. | Dezelfde gevallen vallen onder de definitie. |
| Hoefsmid afzonderlijk kunnen registreren | Behoud `ex:smid` en geef hoefsmid een eigen URI. | Registraties op smid blijven bruikbaar. Soms kun je ze met brononderzoek verfijnen. |
| De bestaande URI van smid voortaan voor hoefsmid gebruiken | Wijs het voorstel af. | Je zou alle gekoppelde makers een specialisatie toekennen waarvoor bewijs kan ontbreken. |

Een nieuwe URI voor hoefsmid maakt de oude URI voor smid dus niet overbodig. Beide concepten blijven in gebruik.

## Wanneer vervang je een URI?

Bij de hoefsmid blijven beide URI's in gebruik. Wanneer raad je het gebruik van een bestaande URI dan wél af?

Neem "smeder" uit hoofdstuk 7. Stel dat de redactie de definities en de registraties heeft vergeleken. "Smeder" en "smid" blijken in deze thesaurus twee namen voor hetzelfde ambacht. De redactie kiest `ex:smid` voor nieuwe registraties.

Voeg in dat geval aan de bestaande beschrijving van `ex:smeder` de volgende uitspraken toe. Dit voorbeeld staat los van de oefening met de hoefsmid.

```turtle
@prefix ex:   <https://example.org/ambachten/> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix dct:  <http://purl.org/dc/terms/> .

ex:smeder owl:deprecated true ;
    dct:isReplacedBy ex:smid .
```

Met `owl:deprecated true` raad je gebruik van de oude URI af. Met `dct:isReplacedBy` wijs je de opvolger aan. Geen van beide uitspraken wijzigt een bestaande registratie of regelt een doorverwijzing op het web.

### Wat doe je met bestaande verwijzingen?

Houd de beschrijving op de oude URI bereikbaar. Zoek in je eigen gegevens naar verwijzingen en stuur afnemers de oude en de nieuwe URI. Als beide begrippen in alle betrokken registraties hetzelfde betekenen, kun je de verwijzingen in één keer omzetten. Leg vast welke records je hebt aangepast en waarom.

Splits je een oud concept op en vervalt het overkoepelende begrip? Raad de oude URI dan af en beschrijf de mogelijke opvolgers. Kies per registratie op basis van de bron. Geeft die geen uitsluitsel, behoud dan de oude verwijzing en markeer de registratie voor beoordeling.

## Oefening met erfgoedlab

Werk in een schone kopie van het sjabloon, vanuit de hoofdmap. Je hebt Git, Python, RDFLib en pySHACL nodig. De voorbeelden gaan uit van de oorspronkelijke bestanden.

### 1. Zoek waar het concept voorkomt

```bash
git switch -c concept-hoefsmid
git grep -n -e 'ex:smid' -e 'hoefsmid' -- thesaurus data
```

Je vindt onder meer deze regel.

```text
data/objecten.trig:7:        ex:vervaardigdDoor ex:smid .
```

Met `git grep` vind je deze schrijfwijze in de door Git gevolgde bestanden. Een andere prefix, een uitgeschreven URI of een registratie bij een ander museum kan buiten beeld blijven. Vraag afnemers daarom ook hoe zij de URI gebruiken.

### 2. Kijk door de ogen van de afnemer

Stel dat het museum zoekt op Nederlandse voorkeurslabels en alternatieve labels. Het toont de voorwerpen die rechtstreeks aan het gevonden concept gekoppeld zijn.

Het script `controle/zoek-ambacht.py` doet wat een zoekdienst doet. Het laadt de thesaurus en `data/objecten.trig` en voert deze query uit met jouw zoekterm.

```sparql
PREFIX ex:   <https://example.org/ambachten/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT DISTINCT ?voorwerp ?ambacht WHERE {
  ?ambacht (skos:prefLabel|skos:altLabel) "hoefsmid"@nl .
  GRAPH ex:graph-objecten {
    ?voorwerp ex:vervaardigdDoor ?ambacht .
  }
}
```

Voorspel eerst de uitkomst. Draai het dan.

```bash
python controle/zoek-ambacht.py thesaurus/ambachten.ttl hoefsmid
```

```text
ex:object-1 via ex:smid
```

Je vindt de gereedschapskist via `ex:smid`. Onthoud dit resultaat. Je voert straks dezelfde zoekvraag nog eens uit.

### 3. Geef hoefsmid een eigen URI

Bewaar eerst een kopie voor de vergelijking. Gebruik hiervoor een vrije bestandsnaam.

```bash
python -c "from shutil import copyfile; copyfile('thesaurus/ambachten.ttl', 'oud.ttl')"
```

Vervang in het blok van `ex:smid` één regel.

```diff
-    skos:altLabel "hoefsmid"@nl ;
+    skos:narrower ex:hoefsmid ;
```

Voeg onderaan hetzelfde bestand het nieuwe concept toe.

```turtle
ex:hoefsmid a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "hoefsmid"@nl ;
    skos:definition "Smid die paarden beslaat."@nl ;
    skos:broader ex:smid .
```

We volgen hier de werkwijze van het sjabloon. Bij smid en metaalbewerker staan ook beide richtingen van de relatie expliciet in het bestand.

Laat de gereedschapskist voorlopig staan zoals ze is.

### 4. Controleer de wijziging

```bash
git diff --stat
python controle/rdf-diff.py oud.ttl thesaurus/ambachten.ttl
```

Git telt zeven toegevoegde regels en één verwijderde regel. Het script telt triples.

```text
1 verwijderd, 6 toegevoegd, 23 ongewijzigd.
```

De extra witregel telt voor Git mee. Het script geeft afsluitcode 1 zodra het verschillen vindt. Dat verwacht je hier. Verwijder daarna alleen de tijdelijke kopie `oud.ttl` die je zelf hebt gemaakt.

```bash
pyshacl --allow-warnings -s shapes/concept-shape.ttl thesaurus/ambachten.ttl
```

Je krijgt `Conforms: True` en de bestaande waarschuwing over de ontbrekende definitie van `ex:schilder`. De shape controleert nergens of een hoefsmid een soort smid is. Die beoordeling ligt bij de vakredactie.

### 5. Zoek de kist opnieuw

Draai het script opnieuw, nu op de gewijzigde thesaurus. Probeer beide zoektermen.

```bash
python controle/zoek-ambacht.py thesaurus/ambachten.ttl hoefsmid
python controle/zoek-ambacht.py thesaurus/ambachten.ttl smid
```

```text
Geen resultaat.
ex:object-1 via ex:smid
```

| Zoekterm | Voor de wijziging | Na de wijziging |
| --- | --- | --- |
| hoefsmid | De kist, via het alternatieve label van smid | Geen resultaat |
| smid | De kist | De kist |

Dit verklaart het telefoontje. De zoekterm leidt nu naar een ander concept. De registratie verwijst nog steeds naar smid.

Een zoekdienst kan bij "smid" ook alle specifiekere ambachten meenemen. Andersom levert dat problemen op. Wie bij "hoefsmid" alle smeden toont, vindt ook de maker van de sierhekken.

## Leg vast waarom je de kist ongemoeid laat

```bash
git add thesaurus/ambachten.ttl
git diff --staged
git commit -m "Geef hoefsmid een eigen URI zodat registratoren het specialisme kunnen vastleggen"
```

Open in je eigen repository een pull request zoals in [hoofdstuk 5](../deel-a/05-samenwerken-op-github.md). Geef de reviewer ook de reden voor de wijziging die je bewust achterwege liet.

> **Aanleiding**  
> Registratoren willen onderscheid kunnen maken tussen smeden en hoefsmeden.
>
> **Besluit**  
> Hoefsmid krijgt een eigen URI onder smid. De URI en de definitie van smid blijven gelijk. We verwijderen "hoefsmid" als alternatief label bij smid.
>
> **Gevolg**  
> Met de geteste zoekvraag verdwijnt de gereedschapskist uit de resultaten voor "hoefsmid". De registratie vermeldt alleen smid. We hebben geen bron die een specialisatie bevestigt.
>
> **Verzoek aan de beoordelaars**  
> Wil de vakredactie de afbakening beoordelen? Wil de collectiebeheerder nagaan of de oorspronkelijke documentatie meer vertelt over de maker?

De vakredactie beslist in dit voorbeeld over de begrippen. De collectiebeheerder beslist over de registratie. Spreek vooraf af wie na beide beoordelingen de wijziging mag samenvoegen en publiceren.

## Wanneer maak je een nieuwe release?

Een release geeft afnemers een vaste versie waarnaar ze kunnen verwijzen. Voor deze oefening hanteren we de volgende afspraken.

| Wat verandert er? | Wanneer publiceer je? |
| --- | --- |
| Je herstelt een tikfout in de toelichting zonder gevolgen voor het gebruik. | Neem de correctie mee in de volgende geplande release. |
| Je voegt een concept toe dat registratoren willen gebruiken. | Publiceer een nieuwe versie voordat registratoren de URI in gebruik nemen. Dat kan bij de geplande release als ze daarop kunnen wachten. |
| Je raadt een URI af of verandert welke resultaten een zoekvraag oplevert. | Kondig de wijziging vooraf aan en spreek een publicatiedatum af. Maak een aparte release als afnemers hun overstap daarop moeten afstemmen. |

Bij de hoefsmid verandert een bestaande zoekuitkomst. Spreek met het museum af wanneer het de zoekindex kan bijwerken. Kan dat bij de geplande release, dan volstaat die. Moet het museum eerder met de nieuwe URI werken, publiceer dan eerder een versie en leg met een Git-tag vast welke bestanden daarbij horen.

## Wat vertel je de afnemers?

Gebruikt een afnemer de labels in een zoekindex? Geef die afnemer dan vóór publicatie de kans om de gewijzigde zoekresultaten te testen. Volg voor het versienummer de afspraken van je project.

Een bericht voor het wijzigingsoverzicht kan zo kort zijn.

> **Hoefsmid heeft een eigen URI gekregen**  
> Gebruik voortaan `https://example.org/ambachten/hoefsmid` als je bron vermeldt dat de maker hoefsmid was. De URI `https://example.org/ambachten/smid` blijft geldig. Zet bestaande verwijzingen naar smid alleen om als de bron daarvoor voldoende informatie geeft.
>
> "Hoefsmid" vervalt als alternatief label bij smid. Werk je zoekindex bij en controleer de resultaten voor beide zoektermen.

## Tot slot

De collectiebeheerder belt terug. Ze heeft de oude inventariskaart gevonden. Daar staat met potlood op geschreven:

> Afkomstig uit de werkplaats van een hoefsmid.

Pas je nu `ex:vervaardigdDoor` aan?

Denk eerst na over wat de kaart zegt. Van wie was de kist? Wie gebruikte haar? Wie maakte haar?

De kaart vertelt je waar de kist vandaan kwam. Wie haar maakte, weten we nog steeds niet.

## Controlevraag

Waarom is een nieuwe URI voor hoefsmid veiliger dan de definitie van smid aanpassen?

Antwoord: bestaande registraties verwijzen naar de URI van smid. Welke specialisatie de registrator destijds voor ogen had, kunnen we daaruit niet afleiden. Pas je de definitie van smid aan, dan schrijf je al die registraties alsnog een specialisatie toe waarvoor bewijs kan ontbreken. Een nieuwe URI voor hoefsmid maakt een preciezere registratie mogelijk en laat de bestaande betekenis intact.
