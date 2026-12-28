# Oefening: een mergeconflict in Turtle

## Doel

Na deze oefening los je een mergeconflict in een thesaurus op. Je controleert daarna of het bestand nog geldig is.

## Wat is een conflict

Twee collega's wijzigen dezelfde regel op verschillende branches. Git kan niet kiezen en stopt de merge. Jij beslist wat er in het bestand komt.

In RDF is dit extra gevaarlijk. Git leest tekstregels, geen triples. Als je een markering laat staan, is je Turtle-bestand ongeldig. `git add` merkt dat niet.

## Voorbereiding

Je hebt een kopie van het sjabloon [erfgoedlab](https://github.com/jolietjakeblues/erfgoedlab) nodig en Python met `rdflib`. Maak een kopie met "Use this template" op GitHub en clone die. Noem de map `erfgoedlab` of pas het commando hieronder aan.

```
python -m pip install rdflib
cd erfgoedlab
python oefeningen/maak-conflict.py
```

Het script maakt de map `mergeconflict-oefening` naast `erfgoedlab`. Je ziet:

```
Auto-merging thesaurus/ambachten.ttl
CONFLICT (content): Merge conflict in thesaurus/ambachten.ttl
Automatic merge failed; fix conflicts and then commit the result.
```

## Het verhaal

- Collega A maakte de definitie van `smid` specifieker: ijzer en smeden.
- Collega B noemde hamer en aambeeld.
- Beide wijzigingen zijn goed. Jij voegt ze samen.

## Stap 1: zie wat er aan de hand is

```
cd ../mergeconflict-oefening
git status -sb
```

```
## main
UU thesaurus/ambachten.ttl
```

`UU` betekent dat beide kanten het bestand wijzigden en dat er een conflict is.

## Stap 2: open het bestand

Zoek in `thesaurus/ambachten.ttl` naar `<<<<<<<`. Je ziet dit:

```
<<<<<<< HEAD
    skos:definition "Ambachtsman die ijzer in de smidse verhit en smeedt."@nl ;
=======
    skos:definition "Ambachtsman die metaal vormt met hamer en aambeeld."@nl ;
>>>>>>> definitie-smid-collega-b
```

| Deel | Betekenis |
| --- | --- |
| Tussen `<<<<<<< HEAD` en `=======` | Jouw kant: de branch waarop je staat (`main`, met de wijziging van collega A) |
| Tussen `=======` en `>>>>>>>` | De kant van de branch die je samenvoegt (collega B) |

## Stap 3: laat Git eerst de schade tonen

Zonder oplossing is het bestand geen geldige Turtle. Controleer dat:

```
python -c "from rdflib import Graph; Graph().parse('thesaurus/ambachten.ttl', format='turtle')"
```

Je krijgt een lange foutmelding. De laatste regel eindigt op:

```
rdflib.plugins.parsers.notation3.BadSyntax
```

De rest van de melding verschilt per versie van `rdflib`. Een foutmelding betekent: het bestand is niet te lezen.

## Stap 4: los het op

Vervang de vijf regels (de drie markeringen en de twee definities) door één regel:

```
    skos:definition "Ambachtsman die ijzer en ander metaal met hamer en aambeeld vormt in de smidse."@nl ;
```

Let op:

- Haal alle drie de markeringen weg: `<<<<<<<`, `=======` en `>>>>>>>`.
- Houd de `;` aan het einde van de regel.
- Kies zelf de tekst. Je mag een van beide kanten nemen of ze combineren.

## Stap 5: controleer voordat je vastlegt

```
python -c "from rdflib import Graph; print(len(Graph().parse('thesaurus/ambachten.ttl', format='turtle')), 'triples')"
```

```
24 triples
```

Zoek ook naar achtergebleven markeringen:

```
git grep -n "<<<<<<<\|>>>>>>>" -- thesaurus
```

Geen uitvoer betekent dat er niets achterbleef.

## Stap 6: leg de oplossing vast

```
git add thesaurus/ambachten.ttl
git commit -m "Voeg de twee definities van smid samen"
git log --oneline --graph --all
```

```
*   4c1c301 Voeg de twee definities van smid samen
|\
| * f85182f Noem hamer en aambeeld in definitie smid
* | f42adf4 Maak definitie smid specifieker voor ijzer
|/
* 4230aee Begin met thesaurus ambachten
```

De hashes zijn bij jou anders. De vorm blijft gelijk: twee lijnen die samenkomen in een merge commit.

## Controlevragen

1. Waarom meldt `git add` niets als je een markering vergeet?
2. Welke controle vangt het wel?
3. Wat doe je als je er niet uitkomt?

??? success "Antwoorden"
    1. Git controleert de inhoud niet. Voor Git is de markering gewone tekst.
    2. Een syntaxiscontrole (`rdflib`) of de automatische controle op GitHub. Zie hoofdstuk 13.
    3. Stop met `git merge --abort`. Je staat dan weer op de situatie van voor de merge. Overleg met de collega die de andere wijziging maakte.

## Extra: voorkom conflicten

- Houd branches kort en klein.
- Spreek af wie welke concepten bewerkt.
- Gebruik één eigenschap per regel, zodat een wijziging maar één regel raakt (hoofdstuk 8).
- Haal vaak de nieuwste versie van `main` binnen met `git pull`.

## Eindopdracht

Maak zelf een conflict op een andere regel, bijvoorbeeld `skos:altLabel`. Los het op en controleer het met `rdflib`.
