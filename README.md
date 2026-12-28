# Verda Stelo ⭐ – Esperanto lernen

Eine freie, Duolingo-artige Lern-App für Esperanto, für **Deutschsprachige**.
Als **Android-App** funktioniert sie komplett offline. Alternativ läuft sie als **Web-App** auf dem eigenen Server (z. B. Raspberry Pi mit Docker).

* **Kurs „Esperanto für Deutschsprachige“**: 8 Module, 45 Lektionen, über 570 Wörter und 420 Sätze, alle Zeitformen, Grammatik-Erklärungen auf Deutsch
* **Gespräche**: zu jeder Lektion ein kurzes Wechselgespräch zum Mitlesen und Anhören (zwei Stimmen), dazu Aufgaben „Was sagt Lina?“
* **Übungen**: Bildkarten, Multiple Choice, Eintippen (mit x-System `cx` → ĉ), Hörverständnis, Sätze aus Wortbausteinen. Satzzeichen zählen nie als Fehler, und bei den Wortbausteinen gilt auch eine andere richtige Esperanto-Wortstellung (Adjektiv vor/nach dem Nomen, Zeitangaben vorne/hinten)
* **Lektions-Quiz**: 10 Fragen ohne Hilfen, 1 bis 3 Sterne als Anreiz, alte Lektionen zu wiederholen
* **Minispiele**: Galgenmännchen, Wortsalat, Memory und 60-Sekunden-Rennen mit den Wörtern aus deinen Lektionen
* **Wörterbuch und Statistik**: das Wörterbuch füllt sich Lektion für Lektion, die Statistik zeigt Übungstage, Trefferquote und die schwierigsten Wörter
* **Abwechslung**: je Lektion bis zu 15 Aufgaben mit vielen verschiedenen Wörtern, dasselbe Wort nie direkt hintereinander, dazu Wiederholungen aus früheren Lektionen
* **Zuhören**: Bildkarten, Sätze und Wortbausteine werden beim Antippen vorgelesen, nach dem Prüfen auch die Lösung
* **Einstellungen**: Ton aus (dann ohne Höraufgaben), Sonderzeichen-Leiste aus für eigene Esperanto-Tastaturen, Hell- und Dunkelmodus
* **Vulpo**: das Maskottchen lobt, tröstet, meldet Fortschritte, gibt Tipps und stellt ein Wort des Tages vor (auch per Tipp auf den Stern oben links)
* **Dranbleiben**: Tagesziel, Serie 🔥, Tagesaufgabe, Wiederholung in wachsenden Abständen, tägliche Erinnerung (Android-App)
* **Frei**: kein Konto, kein Tracking, keine Werbung. Software AGPL-3.0, Kurs CC BY-SA 4.0

> **English:** Verda Stelo is a free, offline Esperanto course app (currently for German speakers), based on [LibreLingo](https://github.com/kantord/LibreLingo). Contributions, especially course content and translations, are welcome.

<p>
<img src="fastlane/metadata/android/de-DE/images/phoneScreenshots/1.png" width="160">
<img src="fastlane/metadata/android/de-DE/images/phoneScreenshots/2.png" width="160">
<img src="fastlane/metadata/android/de-DE/images/phoneScreenshots/3.png" width="160">
<img src="fastlane/metadata/android/de-DE/images/phoneScreenshots/5.png" width="160">
</p>

## Installieren

* **Android (Beta):** APK unter [Releases](https://github.com/Hadewin666/verda-stelo/releases) herunterladen. Bequemer geht es mit [Obtainium](https://obtainium.imranr.dev/), dann kommen Updates automatisch. Schritt für Schritt: **[Anleitung für Obtainium](OBTAINIUM.md)**
* **F-Droid:** beantragt

* **Im Browser (PC, iPhone, …):** https://hadewin666.github.io/verda-stelo/ – funktioniert nach dem ersten Besuch auch offline und lässt sich als App installieren.

Der Lernstand liegt nur auf dem jeweiligen Gerät. Unter ⚙️ → **Lernstand** kannst du ihn als Datei sichern und auf einem anderen Gerät laden.

Ist auf dem Handy auch die App Alivo installiert (ab 0.14.0), teilen beide Apps gelernte Wörter direkt miteinander. Wörter aus Alivo stehen im Wörterbuch unter „Aus Alivo“.

## Aufbau

```
android/         Android-App (Java, keine Fremdbibliotheken): WebView + lokale Inhalte + Erinnerung
app/             Web-App (angepasstes LibreLingo, Svelte/Sapper) und Kurs-Exporter (Python)
kurs/            Der Esperanto-Kurs (LibreLingo-YAML + Grammatik-Erklärungen)
kurs-werkzeug/   Werkzeug zum Erzeugen und Prüfen des Kurses
fastlane/        Store-Texte und Screenshots (F-Droid)
fdroid/          Entwurf des F-Droid-Build-Rezepts
scripts/         Build-Skripte
Dockerfile, docker-compose.yml, nginx/, homeassistant/   Selbst hosten als Web-App
```

## Android-App bauen

Voraussetzungen: Node.js ≥ 18, Python 3 mit venv, JDK 17, Android SDK.

```bash
./scripts/build-android-assets.sh   # Kurs exportieren, Sprachdateien übernehmen, Web-App bauen
cd android && gradle assembleDebug  # oder das Projekt "android" in Android Studio öffnen
```

Release-APKs baut GitHub Actions automatisch, sobald ein Tag wie `v0.1.0-beta` gepusht wird. Die Anleitung steht in [VEROEFFENTLICHEN.md](VEROEFFENTLICHEN.md).

## Web-Version auf GitHub Pages

Der Workflow `.github/workflows/web.yml` baut die Web-App bei jeder Änderung auf `main` und veröffentlicht sie. Einmalig nötig: **Settings → Pages → Source: GitHub Actions**. Von Hand baut man sie für einen Unterordner so:

```bash
WEB_BASIS=verda-stelo ./app/scripts/build.sh   # Kurs vorher nach app/courses/esperanto-de kopieren
```

## Als Web-App selbst hosten (Docker)

```bash
docker compose up -d --build        # danach http://<server>:8095
```

Für die Installation als Handy-App (PWA) wird HTTPS gebraucht, zum Beispiel über einen Reverse Proxy wie Caddy. Optional erinnert Home Assistant täglich ans Üben (`homeassistant/esperanto.yaml`, Webhook-Adresse in `.env`).

## Kurs bearbeiten

Wörter, Sätze und Emojis stehen kompakt in `kurs-werkzeug/course_data.py` (die Lektionen ab 0.6 – Zeitformen, Kalender und Uhrzeit, Natur, Sport – in `kurs_v06.py` mit eigenem Mini-Wörterbuch `woerterbuch_v06.py`), die Grammatik-Texte in `intros.py`, die Wechselgespräche in `gespraeche.py`:

```bash
cd kurs-werkzeug && pip install pyyaml && python3 build_course.py ../kurs
```

Das Werkzeug prüft, ob jedes Wort aus den Sätzen und Gesprächen im Mini-Wörterbuch steht. Jede Lektion hat eine feste `id`, an der der Lernfortschritt hängt. Neue Lektionen bekommen deshalb immer eine neue Nummer.

### Sprachausgabe

Die Sprachdateien liegen fertig in `kurs/sprache/` (eine MP3 pro Wort oder Satz, Übersicht in `sprache.tsv`). Zum Bauen der App wird deshalb keine Sprachsynthese gebraucht.

* Nach einer Kursänderung erzeugt der GitHub-Workflow **Sprachausgabe** die fehlenden Dateien mit RHVoice und committet sie. Danach `git pull`, **bevor** du eine neue Version taggst.
* Lokal geht es auch, mit den Paketen `rhvoice`, `rhvoice-esperanto` und `ffmpeg`: `app/scripts/sprache.py erzeugen <voice.json> kurs/sprache kurs/aufnahmen`.
* In den Gesprächen spricht eine zweite, tiefere Stimme (Spomenka mit 65 % Tonhöhe) die männlichen Rollen.
* **Eigene Aufnahmen** in `kurs/aufnahmen/` ersetzen die Computerstimme. Am bequemsten mit dem **Aufnahme-Studio**: `python3 app/scripts/aufnahme-studio.py` startet eine Seite für Handy oder PC, die Text für Text durch den Kurs führt. Details in [kurs/aufnahmen/LIESMICH.md](kurs/aufnahmen/LIESMICH.md).

Korrekturen und neue Lektionen gerne als Issue oder Pull Request, Hilfe aus der Esperanto-Community ist sehr willkommen! 💚

## Lizenzen und Dank

* Software: **AGPL-3.0-or-later**. Basiert auf [LibreLingo](https://github.com/kantord/LibreLingo) von Dániel Kántor und Mitwirkenden.
* Kursinhalte (`kurs/`): **CC BY-SA 4.0**
* Maskottchen **Vulpo**: Hadewin666, erstellt mit einem KI-Bildgenerator, CC BY-SA 4.0 (Quellbilder und Werkzeug in [design/vulpo](design/vulpo))
* Sprachausgabe: erzeugt mit [RHVoice](https://github.com/RHVoice/RHVoice), Esperanto-Stimme [„Spomenka“](https://github.com/RHVoice/Spomenka-epo) (Sprecherin Spomenka Štimec), GPL-3.0
* Soundeffekte: eigens erzeugt, CC0

## Entstehung

Verda Stelo ist mit umfangreicher Hilfe eines KI-Assistenten (Claude von Anthropic) entstanden. Große Teile des Android-Codes, der Anpassungen an LibreLingo, der Build-Skripte und der Kursinhalte hat die KI geschrieben. Ich teste die App selbst und pflege das Projekt. Gerade beim Kurs freue ich mich über Korrekturen von Esperanto-Sprechenden.

> **English:** This app was developed with substantial help from an AI assistant (Claude by Anthropic), which wrote large parts of the code and course content. I test the app myself and maintain the project. Corrections, especially to the course, are very welcome.
