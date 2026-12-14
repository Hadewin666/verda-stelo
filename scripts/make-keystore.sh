#!/bin/sh
# Erstellt den Signier-Schluessel fuer die Android-App (nur EINMAL ausfuehren!)
# und gibt ihn als Base64 fuer das GitHub-Secret KEYSTORE_BASE64 aus.
set -eu
KS="${1:-verdastelo-release.jks}"
ALIAS="verdastelo"
if [ -e "$KS" ]; then
    echo "$KS existiert schon. Nicht ueberschreiben, sonst sind keine Updates mehr moeglich!" >&2
    exit 1
fi
keytool -genkeypair -v -storetype PKCS12 -keystore "$KS" -alias "$ALIAS" \
    -keyalg RSA -keysize 4096 -validity 10000 -dname "CN=Hadewin666, O=Verda Stelo"
base64 -w0 "$KS" > "$KS.base64.txt"
echo
echo "Fertig. Jetzt bei GitHub unter Settings > Secrets and variables > Actions anlegen:"
echo "  KEYSTORE_BASE64   = Inhalt von $KS.base64.txt"
echo "  KEYSTORE_PASSWORD = das eben eingegebene Passwort"
echo "  KEY_PASSWORD      = dasselbe Passwort"
echo "  KEY_ALIAS         = $ALIAS"
echo
echo "WICHTIG: $KS und das Passwort sicher aufbewahren (z. B. Vaultwarden + Backup)."
echo "Ohne diese Datei kann niemand mehr Updates fuer die App ausliefern."
