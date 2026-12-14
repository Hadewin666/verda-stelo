#!/usr/bin/env python3
"""Erzeugt die Sprachausgabe (MP3) fuer alle Hoer-Aufgaben eines exportierten Kurses.

Nutzt espeak-ng (Stimme "eo") komplett offline. Bereits vorhandene Dateien werden
uebersprungen, nicht mehr benoetigte geloescht.

Aufruf: generate_audio.py <kurs-json-ordner> <voice-ordner>
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VOICE = "eo"
SPEED = "140"  # Woerter pro Minute, etwas langsamer als Standard (175)


def collect(course_dir: Path):
    texts = {}
    for path in sorted((course_dir / "challenges").glob("*.json")):
        for challenge in json.loads(path.read_text(encoding="utf-8")).get("challenges", []):
            if challenge.get("type") == "listeningExercise":
                texts[challenge["audio"]] = challenge["answer"]
    return texts


def encode(wav: Path, mp3: Path):
    if shutil.which("lame"):
        cmd = ["lame", "--quiet", "-V", "6", str(wav), str(mp3)]
    else:
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-q:a", "6", str(mp3)]
    subprocess.run(cmd, check=True)


def main(course_dir, voice_dir):
    course_dir, voice_dir = Path(course_dir), Path(voice_dir)
    voice_dir.mkdir(parents=True, exist_ok=True)
    texts = collect(course_dir)
    created = 0
    with tempfile.TemporaryDirectory() as tmp:
        for audio_id, text in texts.items():
            target = voice_dir / f"{audio_id}.mp3"
            if target.exists():
                continue
            wav = Path(tmp) / "tts.wav"
            subprocess.run(["espeak-ng", "-v", VOICE, "-s", SPEED, "-w", str(wav), text], check=True)
            encode(wav, target)
            created += 1
    removed = 0
    for old in voice_dir.glob("*.mp3"):
        if old.stem not in texts:
            old.unlink()
            removed += 1
    print(f"Audio: {len(texts)} Hoer-Aufgaben, {created} neu erzeugt, {removed} entfernt")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
