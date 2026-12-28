# Quiz per deel

Klap het antwoord open nadat je zelf hebt nagedacht.

## Deel A: Git en GitHub

**1. Wat is het verschil tussen `git add` en `git commit`?**

??? success "Antwoord"
    `git add` zet wijzigingen klaar in het staging area. `git commit` legt wat klaarstaat vast in de geschiedenis.

**2. Je hebt `README.md` en `ambachten.ttl` aangepast en wilt ze apart vastleggen. Wat doe je?**

??? success "Antwoord"
    `git add README.md`, `git commit -m "..."`, en dan hetzelfde voor `ambachten.ttl` met een eigen bericht.

**3. Wat doet `git fetch` dat `git pull` niet doet?**

??? success "Antwoord"
    `git fetch` haalt alleen op en laat je werkbestanden ongemoeid. `git pull` haalt op en voegt direct samen.

**4. Waarom werk je op een branch in plaats van op `main`?**

??? success "Antwoord"
    Je werk raakt `main` niet totdat het gereviewd en samengevoegd is. Mislukt het, dan gooi je de branch weg.

**5. Je hebt per ongeluk een verkeerd bericht gecommit, nog niet gepusht. Wat doe je?**

??? success "Antwoord"
    `git commit --amend -m "Nieuw bericht"`.

## Deel B: Linked data in de praktijk

**6. Waarom toont `git diff` bij een herordende Turtle-export veel regels, terwijl er niets veranderde?**

??? success "Antwoord"
    Git vergelijkt tekstregels, geen triples. Een andere volgorde of opmaak geeft andere regels met dezelfde betekenis.

**7. Een Turtle-bestand heeft een achtergebleven `<<<<<<<` na een merge. Welke controle vangt dat?**

??? success "Antwoord"
    Een syntaxiscontrole met `rdflib` of `riot`. `git add` meldt niets.

**8. Wat controleert SHACL dat een syntaxiscontrole niet controleert?**

??? success "Antwoord"
    Of de gegevens aan de vastgelegde regels voldoen, bijvoorbeeld een Nederlands prefLabel per concept.

**9. Wanneer hoort een bestand niet in Git?**

??? success "Antwoord"
    Bij zeer grote bestanden en bij tussenresultaten die je met een script kunt reproduceren. Kies dan Git LFS, een release of een archief.

**10. Je hebt een wachtwoord gecommit en gepusht. Wat doe je eerst?**

??? success "Antwoord"
    Trek het wachtwoord in en maak een nieuw. Daarna haal je het uit de geschiedenis. Alleen verwijderen uit het volgende bestand is niet genoeg.

## Deel C: kwaliteit en verantwoording

**11. Hoe achterhaal je waarom een concept is afgeraden?**

??? success "Antwoord"
    Met `git log -S` vind je de commit. De pull request bij die commit toont de reden en de review.

**12. Wat laat branch protection afdwingen?**

??? success "Antwoord"
    Dat niemand rechtstreeks op `main` pusht, dat een review verplicht is en dat de controles slagen vóór het samenvoegen.
