"""Test de voorbeelden uit hoofdstuk 1 en 2 van het naslagwerk.

Het script voert de commando's uit in een tijdelijke map en vergelijkt de
uitvoer met wat het naslagwerk belooft. Hashes en paden worden genegeerd.

Gebruik: python controle/test-oefeningen.py
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

fouten = []


def git(map_, *args):
    r = subprocess.run(
        ["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
         "-c", "init.defaultBranch=main", *args],
        cwd=map_, text=True, capture_output=True,
    )
    return (r.stdout + r.stderr).strip()


def verwacht(naam, uitvoer, *delen):
    for deel in delen:
        if deel not in uitvoer:
            fouten.append(f"{naam}: mist '{deel}'\n--- uitvoer ---\n{uitvoer}\n---")
    print(("ok      " if not any(naam in f for f in fouten) else "FOUT    ") + naam)


GITIGNORE = """# Tijdelijke bestanden
*.tmp
*.log
.DS_Store

# Python
__pycache__/
.venv/

# Tussenresultaten van ETL
etl/uitvoer/

# Geheimen
.env
"""
GITATTRIBUTES = "*.ttl  text eol=lf\n*.trig text eol=lf\n*.rq   text eol=lf\n*.md   text eol=lf\n"
THESAURUS = """@prefix ex:   <https://example.org/ambachten/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:schema a skos:ConceptScheme ;
    skos:prefLabel "Ambachten"@nl .

ex:smid a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "smid"@nl ;
    skos:definition "Ambachtsman die metaal smeedt."@nl .
"""
WAGENMAKER = """
ex:wagenmaker a skos:Concept ;
    skos:inScheme ex:schema ;
    skos:prefLabel "wagenmaker"@nl .
"""

with tempfile.TemporaryDirectory() as tmp:
    map_ = Path(tmp) / "erfgoedlab"
    map_.mkdir()
    verwacht("hoofdstuk 1: git init", git(map_, "init"), "Initialized empty Git repository")
    (map_ / "README.md").write_text("# erfgoedlab\n", encoding="utf-8")
    (map_ / ".gitignore").write_text(GITIGNORE, encoding="utf-8")
    (map_ / ".gitattributes").write_text(GITATTRIBUTES, encoding="utf-8")
    git(map_, "add", ".gitignore", ".gitattributes", "README.md")
    u = git(map_, "commit", "-m", "Voeg basisbestanden toe")
    verwacht("hoofdstuk 2: eerste commit", u, "(root-commit)", "3 files changed, 19 insertions(+)",
             "create mode 100644 .gitattributes")
    (map_ / "thesaurus").mkdir()
    (map_ / "thesaurus" / "ambachten.ttl").write_text(THESAURUS, encoding="utf-8")
    verwacht("hoofdstuk 2: untracked", git(map_, "status"), "Untracked files:", "thesaurus/")
    git(map_, "add", "thesaurus/ambachten.ttl")
    verwacht("hoofdstuk 2: staged", git(map_, "status"), "Changes to be committed:",
             "new file:   thesaurus/ambachten.ttl")
    u = git(map_, "commit", "-m", "Voeg concept smid toe")
    verwacht("hoofdstuk 2: commit smid", u, "1 file changed, 10 insertions(+)")
    with open(map_ / "thesaurus" / "ambachten.ttl", "a", encoding="utf-8") as f:
        f.write(WAGENMAKER)
    verwacht("hoofdstuk 2: gewijzigd", git(map_, "status"), "Changes not staged for commit:",
             "modified:   thesaurus/ambachten.ttl")
    git(map_, "add", "thesaurus/ambachten.ttl")
    u = git(map_, "commit", "-m", "Voeg concept wagenmaker toe")
    verwacht("hoofdstuk 2: commit wagenmaker", u, "1 file changed, 4 insertions(+)")
    log = git(map_, "log", "--oneline")
    regels = [re.sub(r"^[0-9a-f]{7,} ", "", r) for r in log.splitlines()]
    verwacht("hoofdstuk 2: log", "\n".join(regels),
             "Voeg concept wagenmaker toe\nVoeg concept smid toe\nVoeg basisbestanden toe")

if fouten:
    print("\n" + "\n".join(fouten))
    sys.exit(1)
print("\nAlle voorbeelden kloppen met de uitvoer van git.")
