"""
Sammelt alle Esperanto-Texte, die die App vorlesen kann.

Jeder Text bekommt eine ID (sha256 aus Sprache und Text, wie bei LibreLingo).
Am Ende des Exports wird die Liste als voice.json geschrieben; daraus erzeugt
scripts/sprache.py die Sprachdateien.

Zu jedem Text merken wir uns die Lektion, in der er zuerst vorkommt. Das
Aufnahme-Studio sortiert danach. Woerter, die nur als falsche Auswahl-Bausteine
auftauchen ("nebenbei"), zaehlen erst, wenn sie nirgends richtig vorkommen.
"""

import hashlib

from librelingo_types import Course
from librelingo_utils import (
    audio_id,
    clean_word,
    remove_control_characters_for_display,
)

_texts = {}
_skill = {"nr": 0, "name": ""}
_counter = [0]


def reset():
    _texts.clear()
    _skill.update(nr=0, name="")
    _counter[0] = 0


def set_skill(nr, name):
    "Wird vor dem Export jeder Lektion aufgerufen"
    _skill.update(nr=nr, name=name)


def collected():
    "ID -> {text, lektion, nr, pos[, stimme]}, sortiert nach ID"
    return {
        key: {
            "text": entry["text"],
            "lektion": entry["lektion"],
            "nr": entry["nr"],
            "pos": entry["pos"],
            **({"stimme": entry["stimme"]} if entry["stimme"] != 1 else {}),
        }
        for key, entry in sorted(_texts.items())
    }


def _remember(key, text, nebenbei, stimme=1):
    _counter[0] += 1
    entry = _texts.get(key)
    rang = 1 if nebenbei else 0
    if entry is None or rang < entry["rang"]:
        _texts[key] = {
            "text": text,
            "lektion": _skill["name"],
            "nr": _skill["nr"],
            "pos": _counter[0],
            "rang": rang,
            "stimme": stimme,
        }


def voice(course: Course, text: str, nebenbei=False, stimme=1):
    """ID der Sprachdatei fuer einen Text in der Zielsprache (oder None).

    stimme 2 = zweite (tiefere) Stimme fuer Gespraeche; eigene ID, damit
    derselbe Satz in beiden Stimmen vorliegen kann."""
    if not course.settings.audio_settings.enabled:
        return None
    text = remove_control_characters_for_display(text or "").strip()
    if not text:
        return None
    key = audio_id(course.target_language, text)
    if stimme != 1:
        key = hashlib.sha256(f"{key}|stimme{stimme}".encode("utf-8")).hexdigest()
    _remember(key, text, nebenbei, stimme)
    return key


def voice_word(course: Course, word: str, nebenbei=False):
    "Wie voice(), aber fuer ein einzelnes Wort ohne Satzzeichen, klein geschrieben"
    return voice(course, clean_word(word or "").lower(), nebenbei)
