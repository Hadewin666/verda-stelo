#!/bin/sh
# Baut die Web-App (Kurs, Sprachausgabe, Oberflaeche) und kopiert sie in die
# Android-App nach android/app/src/main/assets/www.
# Benoetigt: Node.js (>= 18) und Python 3 mit venv.
# Die Sprachdateien liegen fertig in kurs/sprache (siehe app/scripts/sprache.py).
set -eu
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
APP="$ROOT/app"
OUT="$ROOT/android/app/src/main/assets/www"

echo "==> Kurs uebernehmen"
rm -rf "$APP/courses/esperanto-de"
mkdir -p "$APP/courses"
cp -r "$ROOT/kurs" "$APP/courses/esperanto-de"

cd "$APP"
if [ ! -d node_modules ]; then
    echo "==> Node-Pakete installieren"
    npx --yes yarn@1.22.22 install --frozen-lockfile --ignore-engines --network-timeout 600000
fi
if [ ! -x .venv/bin/python3 ]; then
    echo "==> Python-Umgebung einrichten"
    python3 -m venv .venv
    .venv/bin/pip install --quiet --prefer-binary -r requirements.txt
fi
PATH="$APP/.venv/bin:$PATH" ./scripts/build.sh

echo "==> In die Android-App kopieren"
rm -rf "$OUT"
mkdir -p "$OUT"
cp -r apps/web/__sapper__/export/. "$OUT/"
# In der App gibt es keinen Service Worker, alles liegt ohnehin lokal
rm -f "$OUT/service-worker.js"
find "$OUT" -name '*.html' -exec sed -i "s#if('serviceWorker' in navigator)navigator.serviceWorker.register('/service-worker.js');##g" {} +
echo "==> Fertig: $OUT"
