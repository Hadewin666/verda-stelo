#!/usr/bin/env python3
"""Sprachausgabe fuer den Kurs.

Die App liest alle Esperanto-Woerter und -Saetze vor. Welche Texte das sind,
schreibt der Kurs-Export nach voice.json (ID -> Text). Die fertigen Sprachdateien
liegen im Repository unter kurs/sprache/<ID>.mp3, damit beim Bauen der App keine
Sprachsynthese noetig ist.

Befehle:
  erzeugen <voice.json> <sprache-ordner> [<aufnahmen-ordner>]
      Fehlende oder veraltete Sprachdateien erzeugen, ueberfluessige loeschen.
      Eigene Aufnahmen haben Vorrang, sonst spricht RHVoice (Stimme Spomenka).
      Braucht RHVoice (Paket rhvoice + rhvoice-esperanto) und ffmpeg.

  kopieren <voice.json> <sprache-ordner> <ziel-ordner>
      Sprachdateien fuer den Build in die Web-App kopieren. Fehlt etwas, bricht
      der Build ab (mit SPRACHE_FEHLT=warnen nur eine Warnung).

  liste <voice.json> [<aufnahmen-ordner>]
      Alle Texte mit dem Dateinamen fuer eine eigene Aufnahme anzeigen.

Eigene Aufnahmen: Datei in den Aufnahmen-Ordner legen, Name = Text in Klein-
buchstaben, x-System statt Hutzeichen, Bindestriche statt Leer- und Satzzeichen.
Beispiel: "Ĉu vi manĝas fromaĝon?" -> cxu-vi-mangxas-fromagxon.mp3 (auch .wav,
.ogg, .webm, .m4a, .flac, .opus). "liste" zeigt die Namen an. Bequemer geht es
mit dem Aufnahme-Studio (aufnahme-studio.py).

Zweite Stimme: In den Wechselgespraechen sprechen zwei Personen. Die zweite
Stimme ist Spomenka etwas tiefer (klingt maennlicher). Eigene Aufnahmen dafuer
bekommen "--2" am Ende, z. B. saluton-lina--2.mp3.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# Stimme fuer alles ohne eigene Aufnahme
STIMME = "spomenka"
TEMPO = 85  # Prozent, etwas langsamer als normal
QUELLE_TTS = f"rhvoice:{STIMME}:{TEMPO}"
# Tonhoehe in Prozent je Stimme (1 = normal, 2 = tiefer fuer die zweite Person)
TONHOEHE = {1: 100, 2: 65}

AUFNAHME_ENDUNGEN = (".mp3", ".wav", ".ogg", ".webm", ".m4a", ".flac", ".opus")
MANIFEST = "sprache.tsv"

# Fuer reproduzierbare MP3-Dateien: keine Metadaten, feste Kodierung
MP3 = ["-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact",
       "-ar", "24000", "-ac", "1", "-codec:a", "libmp3lame", "-q:a", "5"]

X_SYSTEM = str.maketrans({"ĉ": "cx", "ĝ": "gx", "ĥ": "hx", "ĵ": "jx", "ŝ": "sx", "ŭ": "ux"})


def dateiname(text, stimme=1):
    "Name fuer eine eigene Aufnahme, z. B. 'Ĉu vi?' -> 'cxu-vi' (zweite Stimme: 'cxu-vi--2')"
    slug = text.lower().translate(X_SYSTEM)
    slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")
    return slug if stimme == 1 else f"{slug}--{stimme}"


def quelle_tts(stimme=1):
    return QUELLE_TTS if stimme == 1 else f"{QUELLE_TTS}:t{TONHOEHE[stimme]}"


def lade_eintraege(voice_json):
    "ID -> {text, lektion, nr, pos} (aeltere voice.json: ID -> Text)"
    roh = json.loads(Path(voice_json).read_text(encoding="utf-8"))
    eintraege = {}
    for key, wert in roh.items():
        if isinstance(wert, str):
            wert = {"text": wert, "lektion": "", "nr": 0, "pos": 0}
        eintraege[key] = wert
    return eintraege


def lade_texte(voice_json):
    return {key: e["text"] for key, e in lade_eintraege(voice_json).items()}


def lese_manifest(ordner):
    "Zeilen der sprache.tsv als Dicts (Spalten laut Kopfzeile)"
    pfad = Path(ordner) / MANIFEST
    if not pfad.exists():
        return []
    zeilen = pfad.read_text(encoding="utf-8").splitlines()
    kopf = zeilen[0].split("\t") if zeilen else []
    return [dict(zip(kopf, z.split("\t"))) for z in zeilen[1:] if z.strip()]


def lade_manifest(ordner):
    return {z["id"]: z.get("quelle", "") for z in lese_manifest(ordner) if "id" in z}


def schreibe_manifest(ordner, eintraege, quellen):
    "Uebersicht in Kurs-Reihenfolge: Lektion fuer Lektion"
    zeilen = ["id\tquelle\tnr\tlektion\ttext\tstimme"]
    reihe = sorted(
        eintraege.items(),
        key=lambda kv: (kv[1].get("nr", 0), kv[1].get("pos", 0), kv[1]["text"].lower()),
    )
    for key, e in reihe:
        zeilen.append(
            f"{key}\t{quellen[key]}\t{e.get('nr', 0)}\t{e.get('lektion', '')}\t{e['text']}\t{e.get('stimme', 1)}"
        )
    (Path(ordner) / MANIFEST).write_text("\n".join(zeilen) + "\n", encoding="utf-8")


def finde_aufnahmen(ordner):
    gefunden = {}
    if ordner and Path(ordner).is_dir():
        for datei in sorted(Path(ordner).iterdir()):
            if datei.suffix.lower() in AUFNAHME_ENDUNGEN:
                gefunden[datei.stem] = datei
    return gefunden


def quelle_fuer(text, aufnahmen, stimme=1):
    datei = aufnahmen.get(dateiname(text, stimme))
    if datei:
        pruefsumme = hashlib.sha1(datei.read_bytes()).hexdigest()[:10]
        return f"aufnahme:{datei.name}:{pruefsumme}", datei
    return quelle_tts(stimme), None


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)


def sprich(text, ziel, tmp, stimme=1):
    wav = Path(tmp) / "tts.wav"
    subprocess.run(
        ["RHVoice-test", "-p", STIMME, "-r", str(TEMPO), "-t", str(TONHOEHE[stimme]),
         "-q", "max", "-o", str(wav)],
        input=text.encode("utf-8"), check=True, stdout=subprocess.DEVNULL,
    )
    # kurze Stille am Anfang, damit Android den Anfang nicht verschluckt
    ffmpeg("-i", str(wav), "-af", "adelay=80:all=1", *MP3, str(ziel))


def uebernimm_aufnahme(datei, ziel):
    # Stille am Rand entfernen, Lautstaerke angleichen
    filter_ = (
        "highpass=f=70,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,"
        "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,"
        "loudnorm=I=-18:TP=-2:LRA=11,adelay=80:all=1"
    )
    ffmpeg("-i", str(datei), "-af", filter_, *MP3, str(ziel))


def erzeugen(voice_json, ordner, aufnahmen_ordner=None):
    eintraege = lade_eintraege(voice_json)
    texte = {key: e["text"] for key, e in eintraege.items()}
    stimmen = {key: e.get("stimme", 1) for key, e in eintraege.items()}
    ordner = Path(ordner)
    ordner.mkdir(parents=True, exist_ok=True)
    alt = lade_manifest(ordner)
    aufnahmen = finde_aufnahmen(aufnahmen_ordner)
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg fehlt")
    quellen, neu = {}, 0
    with tempfile.TemporaryDirectory() as tmp:
        for key, text in texte.items():
            quelle, datei = quelle_fuer(text, aufnahmen, stimmen[key])
            quellen[key] = quelle
            ziel = ordner / f"{key}.mp3"
            if ziel.exists() and alt.get(key) == quelle:
                continue
            if datei:
                uebernimm_aufnahme(datei, ziel)
            else:
                if not shutil.which("RHVoice-test"):
                    sys.exit("RHVoice fehlt (Pakete rhvoice und rhvoice-esperanto)")
                sprich(text, ziel, tmp, stimmen[key])
            neu += 1
    weg = 0
    for datei in ordner.glob("*.mp3"):
        if datei.stem not in texte:
            datei.unlink()
            weg += 1
    schreibe_manifest(ordner, eintraege, quellen)
    eigene = sum(1 for q in quellen.values() if q.startswith("aufnahme:"))
    print(f"Sprache: {len(texte)} Texte ({eigene} eigene Aufnahmen), "
          f"{neu} neu erzeugt, {weg} entfernt")


def kopieren(voice_json, ordner, ziel):
    texte = lade_texte(voice_json)
    ordner, ziel = Path(ordner), Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    for alt in ziel.glob("*.mp3"):
        alt.unlink()
    fehlt = []
    for key, text in texte.items():
        quelle = ordner / f"{key}.mp3"
        if quelle.exists():
            shutil.copyfile(quelle, ziel / quelle.name)
        else:
            fehlt.append(text)
    print(f"Sprache: {len(texte) - len(fehlt)} von {len(texte)} Dateien uebernommen")
    if fehlt:
        print(f"Es fehlen {len(fehlt)} Sprachdateien, z. B.: " + ", ".join(fehlt[:8]))
        print("Abhilfe: GitHub-Workflow 'Sprachausgabe' laufen lassen und 'git pull', "
              "oder app/scripts/sprache.py erzeugen ... ausfuehren.")
        if os.environ.get("SPRACHE_FEHLT") != "warnen":
            sys.exit(1)


def liste(voice_json, aufnahmen_ordner=None):
    eintraege = lade_eintraege(voice_json)
    aufnahmen = finde_aufnahmen(aufnahmen_ordner)
    namen = {}
    for e in eintraege.values():
        stimme = e.get("stimme", 1)
        namen.setdefault(dateiname(e["text"], stimme), e["text"] + (" (zweite Stimme)" if stimme != 1 else ""))
    offen = 0
    for name, text in sorted(namen.items()):
        da = name in aufnahmen
        offen += not da
        print(f"{'✓' if da else ' '} {name}\t{text}")
    print(f"\n{len(namen)} Texte, davon {len(namen) - offen} mit eigener Aufnahme")


if __name__ == "__main__":
    befehle = {"erzeugen": erzeugen, "kopieren": kopieren, "liste": liste}
    if len(sys.argv) < 3 or sys.argv[1] not in befehle:
        sys.exit(__doc__)
    befehle[sys.argv[1]](*sys.argv[2:])
