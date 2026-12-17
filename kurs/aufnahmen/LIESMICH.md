# Eigene Aufnahmen

Hier können echte Aufnahmen die Computerstimme ersetzen. Eine Aufnahme hat
immer Vorrang vor der Computerstimme (RHVoice).

## Mit dem Aufnahme-Studio (empfohlen)

Im Repository auf dem Pi (oder einem anderen Rechner mit Python 3 und openssl):

```bash
git pull
python3 app/scripts/aufnahme-studio.py
```

Das Studio zeigt zwei Links an. Den **WLAN-Link** (`https://…:8765/?t=…`) auf dem
Handy oder PC öffnen. Beim ersten Mal warnt der Browser vor dem Zertifikat:
„Erweitert“ → „Weiter zu …“. Das ist hier in Ordnung, das Zertifikat hat das
Studio selbst erstellt, und ohne HTTPS gibt der Browser das Mikrofon nicht frei.

Dann Text für Text:

1. 🔊 **Computerstimme** anhören, falls du dir bei der Aussprache unsicher bist
2. ⏺ **antippen, sprechen, wieder antippen**
3. ▶ **anhören**, dann **Speichern & weiter**, oder einfach nochmal aufnehmen

Die Texte kommen Lektion für Lektion in Kurs-Reihenfolge, oben lässt sich eine
Lektion auswählen. Am Ende **⬆ Hochladen** antippen: Das Studio committet die
Aufnahmen und schickt sie zu GitHub. Der Workflow „Sprachausgabe“ wandelt sie
dort um. Danach auf dem Pi einmal `git pull`.

Beenden mit Strg+C. Der Link gilt nur, solange das Studio läuft; beim nächsten
Start gibt es einen neuen.

## Von Hand

**Dateiname** = der Text in Kleinbuchstaben, x-System statt Hutzeichen,
Bindestriche statt Leer- und Satzzeichen:

| Text | Dateiname |
|---|---|
| Saluton, amiko! | `saluton-amiko.mp3` |
| Ĉu vi manĝas fromaĝon? | `cxu-vi-mangxas-fromagxon.mp3` |
| ŝi | `sxi.mp3` |

In den Gesprächen gibt es eine **zweite Stimme** (die Männerrollen, z. B. Tomaso).
Aufnahmen dafür bekommen `--2` am Ende: „Saluton, Lina!“ von Tomaso →
`saluton-lina--2.mp3`. Das Studio zeigt solche Texte mit „zweite Stimme (Mann)“ an.

Erlaubt sind `.mp3`, `.wav`, `.ogg`, `.webm`, `.m4a`, `.flac` und `.opus`.
Stille am Anfang und Ende wird automatisch abgeschnitten, die Lautstärke
angeglichen. Alle Texte mit ihrem Dateinamen stehen in `kurs/sprache/sprache.tsv`
(Spalte „text“) oder zeigt:

```bash
cd app && PYTHONPATH=src python3 -m librelingo_json_export.cli ../kurs /tmp/kurs
python3 scripts/sprache.py liste /tmp/kurs/voice.json ../kurs/aufnahmen
```

Mit dem Einreichen einer Aufnahme stimmst du zu, dass sie unter CC BY-SA 4.0
(wie der Kurs) veröffentlicht wird.
