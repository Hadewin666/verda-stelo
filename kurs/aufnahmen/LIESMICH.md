# Eigene Aufnahmen

Hier können echte Aufnahmen die Computerstimme ersetzen. Eine Aufnahme hat
immer Vorrang vor der Computerstimme (RHVoice).

**Dateiname** = der Text in Kleinbuchstaben, x-System statt Hutzeichen,
Bindestriche statt Leer- und Satzzeichen:

| Text | Dateiname |
|---|---|
| Saluton, amiko! | `saluton-amiko.mp3` |
| Ĉu vi manĝas fromaĝon? | `cxu-vi-mangxas-fromagxon.mp3` |
| ŝi | `sxi.mp3` |

Erlaubt sind `.mp3`, `.wav`, `.ogg`, `.m4a`, `.flac` und `.opus`. Stille am
Anfang und Ende wird automatisch abgeschnitten, die Lautstärke angeglichen.

Alle Texte mit ihrem Dateinamen zeigt:

```bash
cd app && PYTHONPATH=src python3 -m librelingo_json_export.cli ../kurs /tmp/kurs
python3 scripts/sprache.py liste /tmp/kurs/voice.json ../kurs/aufnahmen
```

Nach dem Hochladen (git push) erzeugt der GitHub-Workflow „Sprachausgabe“ daraus
die Sprachdateien in `kurs/sprache`. Danach einmal `git pull`.

Mit dem Einreichen einer Aufnahme stimmst du zu, dass sie unter CC BY-SA 4.0
(wie der Kurs) veröffentlicht wird.
