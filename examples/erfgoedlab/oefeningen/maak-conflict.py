"""Maak een oefenrepository met een mergeconflict in een Turtle-bestand.

Gebruik (vanuit de map erfgoedlab):
    python oefeningen/maak-conflict.py

Er ontstaat een map 'mergeconflict-oefening' naast de map erfgoedlab.
Daarin staat een merge die is gestopt door een conflict.
"""
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
doel = root.parent / "mergeconflict-oefening"

if doel.exists():
    sys.exit(f"{doel} bestaat al. Verwijder de map en probeer opnieuw.")


def git(*args, check=True):
    return subprocess.run(
        ["git", "-c", "user.name=Oefening", "-c", "user.email=oefening@example.org", *args],
        cwd=doel, text=True, capture_output=True, check=check,
    )


doel.mkdir()
(doel / "thesaurus").mkdir()
bron = root / "thesaurus" / "ambachten.ttl"
bestand = doel / "thesaurus" / "ambachten.ttl"
shutil.copy(bron, bestand)

git("init", "-b", "main")
git("add", ".")
git("commit", "-m", "Begin met thesaurus ambachten")

oud = 'skos:definition "Ambachtsman die metaal verhit en bewerkt."@nl'

git("switch", "-c", "definitie-smid-collega-a")
bestand.write_text(bestand.read_text(encoding="utf-8").replace(
    oud, 'skos:definition "Ambachtsman die ijzer in de smidse verhit en smeedt."@nl'), encoding="utf-8")
git("commit", "-am", "Maak definitie smid specifieker voor ijzer")

git("switch", "main")
git("switch", "-c", "definitie-smid-collega-b")
bestand.write_text(bestand.read_text(encoding="utf-8").replace(
    oud, 'skos:definition "Ambachtsman die metaal vormt met hamer en aambeeld."@nl'), encoding="utf-8")
git("commit", "-am", "Noem hamer en aambeeld in definitie smid")

git("switch", "main")
git("merge", "definitie-smid-collega-a")
r = git("merge", "definitie-smid-collega-b", check=False)
print(r.stdout.strip())
print(r.stderr.strip())
print(f"\nKlaar. Ga naar de map: {doel}")
