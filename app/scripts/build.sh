#!/bin/sh
# Baut die komplette Web-App: Kurs exportieren -> Sprachausgabe -> statische Seite
set -eu
cd "$(dirname "$0")/.."

COURSE=esperanto-de
echo "==> Kurs '$COURSE' nach JSON exportieren"
rm -rf "apps/web/src/courses/$COURSE"
PYTHONPATH=src python3 -m librelingo_json_export.cli "courses/$COURSE" "apps/web/src/courses/$COURSE"

echo "==> Sprachausgabe erzeugen (espeak-ng)"
python3 scripts/generate_audio.py "apps/web/src/courses/$COURSE" apps/web/static/voice

echo "==> Web-App bauen"
cd apps/web
NODE_OPTIONS=--openssl-legacy-provider npx sapper export
# Schriftarten werden auch unter /static/files angefragt
mkdir -p __sapper__/export/static
cp -r __sapper__/export/files __sapper__/export/static/files
echo "==> Fertig: apps/web/__sapper__/export"
