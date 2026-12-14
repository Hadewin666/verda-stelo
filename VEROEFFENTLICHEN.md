# Verda Stelo veröffentlichen: Schritt für Schritt

Alles lässt sich vom Raspberry Pi aus per SSH erledigen. Die Befehle kannst du einfach kopieren.

## 0. Vorbereitung (einmalig)

```bash
sudo apt update
sudo apt install -y git gh default-jre-headless unzip
git config --global user.name "Hadewin666"
git config --global user.email "DEINE-MAIL@example.org"
```

Für die Mail-Adresse kannst du auch die anonyme GitHub-Adresse nehmen. Du findest sie unter github.com → Settings → Emails.

## 1. Bei GitHub anmelden

```bash
gh auth login
```

Wähle dabei: **GitHub.com** → **HTTPS** → **Login with a web browser**. Es erscheint ein Code. Öffne auf dem Handy `github.com/login/device` und gib ihn dort ein. Danach kann `git` ohne Passwort pushen.

## 2. Repository anlegen und hochladen

```bash
cd ~
unzip verda-stelo.zip
cd verda-stelo
git init -b main
git add .
git commit -m "Verda Stelo 0.1.0-beta"
gh repo create Hadewin666/verda-stelo --public --source=. --push \
  --description "Esperanto lernen: freie Offline-App für Deutschsprachige (basiert auf LibreLingo)"
```

Danach liegt alles unter https://github.com/Hadewin666/verda-stelo.

## 3. Signier-Schlüssel erstellen (nur EINMAL!)

Jede App-Version muss mit demselben Schlüssel signiert sein, sonst lassen sich Updates nicht installieren.

```bash
~/verda-stelo/scripts/make-keystore.sh ~/verdastelo-release.jks
```

Das Skript fragt nach einem Passwort und ein paar Angaben. Für die Angaben reicht jeweils Enter. Dann die Geheimnisse bei GitHub hinterlegen:

```bash
cd ~/verda-stelo
gh secret set KEYSTORE_BASE64 < ~/verdastelo-release.jks.base64.txt
gh secret set KEYSTORE_PASSWORD      # Passwort eintippen
gh secret set KEY_PASSWORD           # nochmal dasselbe Passwort
gh secret set KEY_ALIAS --body verdastelo
```

⚠️ **Sichere `~/verdastelo-release.jks` und das Passwort**, zum Beispiel im Vaultwarden und zusätzlich auf einem anderen Gerät. Geht beides verloren, kann die App nie wieder aktualisiert werden. Die `.base64.txt`-Datei kannst du danach löschen.

## 4. Erste Beta-Version bauen lassen

```bash
cd ~/verda-stelo
git tag v0.1.0-beta
git push origin v0.1.0-beta
```

GitHub baut jetzt automatisch die APK. Das dauert etwa 5–10 Minuten, den Fortschritt siehst du unter `github.com/Hadewin666/verda-stelo/actions`. Danach liegt die APK unter **Releases** zum Download bereit.

> Falls du die Test-APK aus dem Chat installiert hast: **vorher deinstallieren**. Sie ist mit einem anderen Schlüssel signiert, deshalb lässt sich die neue Version nicht darüber installieren.

## 5. Beta verteilen

* **Direkt:** Link zur Releases-Seite teilen.
* **Obtainium:** Tester tragen `https://github.com/Hadewin666/verda-stelo` in der App [Obtainium](https://obtainium.imranr.dev/) ein und bekommen danach jedes Update automatisch. Das ist der bequemste Beta-Kanal.
* **Esperanto-Community:** Telegram-/Discord-Gruppen, r/Esperanto, Deutsche Esperanto-Jugend, lernu.net-Forum. Bitte um Rückmeldungen über die GitHub-Issues.

## 6. Später: IzzyOnDroid und F-Droid

* **IzzyOnDroid** (https://apt.izzysoft.de/fdroid/) ist ein F-Droid-kompatibles Zusatz-Repository. Es nimmt die APKs direkt aus den GitHub-Releases, die Aufnahme geht meist schnell. Die Anfrage stellst du auf der IzzyOnDroid-Seite.
* **Offizielles F-Droid:** Das Rezept liegt fertig in `fdroid/io.github.hadewin666.verdastelo.yml`. Damit stellst du einen Merge Request an https://gitlab.com/fdroid/fdroiddata (oder du eröffnest dort ein „Request for Packaging“-Issue). F-Droid baut die App dann selbst aus dem Quellcode und **signiert sie mit eigenem Schlüssel**. Wer von der GitHub-Version zur F-Droid-Version wechselt, muss die App einmal neu installieren.
* Die Store-Texte und Screenshots in `fastlane/` übernimmt F-Droid automatisch.

## 7. Neue Version veröffentlichen

1. In `android/app/build.gradle` `versionCode` um 1 erhöhen und `versionName` anpassen, z. B. `2` und `0.2.0-beta`.
2. Änderungen beschreiben in `fastlane/metadata/android/de-DE/changelogs/<versionCode>.txt` (und `en-US`).
3. Committen und pushen:
   ```bash
   git add . && git commit -m "Version 0.2.0-beta" && git push
   ```
4. **Wurde der Kurs geändert**, erzeugt jetzt der Workflow **Sprachausgabe** die neuen Sprachdateien und committet sie. Warten, bis er unter *Actions* grün ist, dann `git pull`. Ohne Kursänderung entfällt das.
5. Taggen:
   ```bash
   git tag v0.2.0-beta && git push origin v0.2.0-beta
   ```
   Fehlen beim Bauen Sprachdateien, bricht der Build mit einem Hinweis ab. Dann Schritt 4 nachholen und den Tag neu setzen (`git tag -d v0.2.0-beta && git push origin :refs/tags/v0.2.0-beta`, danach Schritt 5 wiederholen).
6. Für F-Droid später im fdroiddata-Rezept einen neuen `Builds`-Eintrag ergänzen. Mit `AutoUpdateMode` erkennt F-Droid neue Tags auch selbst.

## Kurz zur Technik

* Die App ist eine schlanke Java-Hülle ohne Fremdbibliotheken. Eine WebView zeigt die Web-App an, die komplett in der APK steckt. Es werden keine Daten ins Internet geschickt.
* Die Berechtigung „Internet“ steht nur vorsichtshalber im Manifest, damit die eingebaute Webansicht auf allen Geräten zuverlässig lädt. Anfragen an fremde Adressen blockiert die App selbst.
* Die tägliche Erinnerung kommt nur, wenn das Tagesziel bis zur eingestellten Uhrzeit noch nicht erreicht ist. Sie ist standardmäßig aus und wird in der App unter dem Tagesziel eingeschaltet.
