"""
Sammelt alle Esperanto-Texte, die die App vorlesen kann.

Jeder Text bekommt eine ID (sha256 aus Sprache und Text, wie bei LibreLingo).
Am Ende des Exports wird die Liste als voice.json geschrieben; daraus erzeugt
scripts/sprache.py die Sprachdateien.
"""

from librelingo_types import Course
from librelingo_utils import (
    audio_id,
    clean_word,
    remove_control_characters_for_display,
)

_texts = {}


def reset():
    _texts.clear()


def collected():
    return dict(sorted(_texts.items()))


def voice(course: Course, text: str):
    "ID der Sprachdatei fuer einen Text in der Zielsprache (oder None)"
    if not course.settings.audio_settings.enabled:
        return None
    text = remove_control_characters_for_display(text or "").strip()
    if not text:
        return None
    key = audio_id(course.target_language, text)
    _texts[key] = text
    return key


def voice_word(course: Course, word: str):
    "Wie voice(), aber fuer ein einzelnes Wort ohne Satzzeichen, klein geschrieben"
    return voice(course, clean_word(word or "").lower())
