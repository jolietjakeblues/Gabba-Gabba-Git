"""Maak labels en issues voor het voorbeeldproject met de GitHub CLI.

Gebruik:
    python project/maak-issues.py --dry-run     toont wat er zou gebeuren
    python project/maak-issues.py               maakt labels en issues aan
    python project/maak-issues.py --project 1   voegt de issues ook toe aan project 1

Je hebt de GitHub CLI nodig (`gh auth login`). Voor een project heb je de
scope `project` nodig: `gh auth refresh -s project`.
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

REPO = "jolietjakeblues/Gabba-Gabba-Git"
OWNER = "jolietjakeblues"
LABELS = {
    "inhoud": ("0E8A16", "Tekst, uitleg en voorbeelden"),
    "test": ("1D76DB", "Commando's en uitvoer controleren"),
    "infra": ("5319E7", "Repository, workflows en instellingen"),
    "site": ("FBCA04", "Website en navigatie"),
}

p = argparse.ArgumentParser()
p.add_argument("--dry-run", action="store_true")
p.add_argument("--project", type=int, help="Nummer van het GitHub-project")
args = p.parse_args()


def gh(*cmd, check=True):
    tekst = "gh " + " ".join(f'"{c}"' if " " in c else c for c in cmd)
    if args.dry_run:
        print(tekst)
        return ""
    r = subprocess.run(["gh", *cmd], text=True, capture_output=True)
    if r.returncode and check:
        sys.exit(f"Mislukt: {tekst}\n{r.stderr}")
    return r.stdout.strip()


for naam, (kleur, omschrijving) in LABELS.items():
    gh("label", "create", naam, "--repo", REPO, "--color", kleur,
       "--description", omschrijving, "--force")

pad = Path(__file__).with_name("backlog.tsv")
with open(pad, encoding="utf-8", newline="") as f:
    for rij in csv.DictReader(f, delimiter="\t"):
        url = gh("issue", "create", "--repo", REPO, "--title", rij["titel"],
                 "--body", rij["beschrijving"], "--label", rij["label"])
        if args.dry_run:
            url = "<url van het issue>"
        if args.project and url:
            gh("project", "item-add", str(args.project), "--owner", OWNER, "--url", url)

print("Klaar." if not args.dry_run else "\nDit was een proefrun. Er is niets aangemaakt.")
