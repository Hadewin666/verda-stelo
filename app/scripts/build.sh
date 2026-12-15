#!/bin/sh
# Baut die komplette Web-App: Kurs exportieren -> Sprachdateien -> statische Seite
set -eu
cd "$(dirname "$0")/.."

COURSE=esperanto-de
echo "==> Kurs '$COURSE' nach JSON exportieren"
rm -rf "apps/web/src/courses/$COURSE"
PYTHONPATH=src python3 -m librelingo_json_export.cli "courses/$COURSE" "apps/web/src/courses/$COURSE"

echo "==> Sprachdateien uebernehmen (liegen fertig im Kurs unter sprache/)"
python3 scripts/sprache.py kopieren "apps/web/src/courses/$COURSE/voice.json" \
    "courses/$COURSE/sprache" apps/web/static/voice

echo "==> Web-App bauen"
cd apps/web
NODE_OPTIONS=--openssl-legacy-provider npx sapper export
# Schriftarten werden auch unter /static/files angefragt
mkdir -p __sapper__/export/static
cp -r __sapper__/export/files __sapper__/export/static/files

echo "==> Pruefen, ob jede Lektion als Seite exportiert wurde"
python3 - "$COURSE" <<'PRUEFUNG'
import json, sys
from pathlib import Path
kurs = sys.argv[1]
daten = json.loads(Path(f"src/courses/{kurs}/courseData.json").read_text(encoding="utf-8"))
fehlt = [
    skill["practiceHref"]
    for modul in daten["modules"]
    for skill in modul["skills"]
    for seite in ("", "introduction/")
    if not Path(f"__sapper__/export/course/{kurs}/skill/{skill['practiceHref']}/{seite}index.html").exists()
    and (seite == "" or skill.get("introduction"))
]
if fehlt:
    sys.exit("Diese Lektionsseiten fehlen im Export: " + ", ".join(sorted(set(fehlt))))
print("Alle Lektionsseiten vorhanden")
PRUEFUNG
echo "==> Fertig: apps/web/__sapper__/export"
