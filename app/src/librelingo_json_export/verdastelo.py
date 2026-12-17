"""
Erweiterungen fuer Verda Stelo, die LibreLingo selbst nicht kennt.

* Ein "Gespräch" in der Lektions-YAML wird zum Wechselgespraech der Lektion
  und zu Aufgaben "Was sagt ...?" (Typ "dialogue").
* wortliste.json: alle Woerter und Saetze je Lektion fuer Woerterbuch und
  Minispiele.

Der YAML-Lader von LibreLingo ignoriert unbekannte Schluessel, deshalb lesen
wir die Dateien hier noch einmal selbst.
"""

from functools import lru_cache
from pathlib import Path

import yaml
from librelingo_types import Course
from librelingo_utils import get_dumb_opaque_id, get_opaque_id, remove_control_characters_for_display
from slugify import slugify

from .challenge_types import _picture
from .dictionary import _define_words_in_sentence
from .voice import voice

DIALOGUE_KEY = "Gespräch"


@lru_cache(maxsize=None)
def _raw_yaml(path: str):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except OSError:
        return {}


def _skill_yaml(course: Course, skill):
    return _raw_yaml(str(Path(course.course_dir) / skill.filename))


def has_dialogue(course: Course, skill) -> bool:
    return bool(_skill_yaml(course, skill).get(DIALOGUE_KEY))


def _clean(text):
    return remove_control_characters_for_display(str(text or "")).strip()


def _line(course: Course, raw, voices):
    who = raw["Wer"]
    text = _clean(raw["Esperanto"])
    return {
        "who": who,
        "text": text,
        "de": _clean(raw["Deutsch"]),
        "audio": voice(course, text, stimme=voices.get(who, 1)),
        "phrase": _define_words_in_sentence(course, text, reverse=True),
    }


def dialogue(course: Course, skill):
    """(Gespraech fuer die App oder None, Liste der Gespraechs-Aufgaben)"""
    raw = _skill_yaml(course, skill).get(DIALOGUE_KEY)
    if not raw:
        return None, []

    voices = {str(name): int(nr) for name, nr in (raw.get("Personen") or {}).items()}
    lines = [_line(course, entry, voices) for entry in raw["Zeilen"]]

    # Wer zuerst spricht, steht links
    order = []
    for line in lines:
        if line["who"] not in order:
            order.append(line["who"])
    people = [
        {"name": name, "voice": voices.get(name, 1), "side": "left" if i == 0 else "right"}
        for i, name in enumerate(order)
    ]

    challenges = []
    for index, entry in enumerate(raw["Zeilen"]):
        wrong = entry.get("Falsche Antworten") or []
        if not wrong or index == 0:
            continue
        line = lines[index]
        options = [{"text": line["text"], "correct": True}] + [
            {"text": _clean(text), "correct": False} for text in wrong
        ]
        challenges.append(
            {
                "type": "dialogue",
                "title": _clean(raw.get("Titel")),
                "context": lines[max(0, index - 2) : index],
                "who": line["who"],
                "side": next(p["side"] for p in people if p["name"] == line["who"]),
                "answer": line["text"],
                "meaning": line["de"],
                "audio": line["audio"],
                "options": options,
                "id": get_dumb_opaque_id("Dialogue", f"{skill.name}|{index}", "dialogue"),
                "priority": 3,
                "group": get_dumb_opaque_id("Group", f"{skill.name}|dialogue|{index}"),
            }
        )

    data = {"title": _clean(raw.get("Titel")), "people": people, "lines": lines}
    return data, challenges


def wordlist(course: Course):
    "Woerter und Saetze je Lektion (fuer Woerterbuch, Spiele, Wort des Tages)"
    result = []
    for module in course.modules:
        for skill in module.skills:
            result.append(
                {
                    "id": get_opaque_id(skill, "Skill"),
                    "practiceHref": slugify(skill.name),
                    "title": skill.name,
                    "module": module.title,
                    "words": [
                        {
                            "eo": _clean(word.in_target_language[0]),
                            "de": _clean(word.in_source_language[0]),
                            "alsoDe": [_clean(t) for t in word.in_source_language[1:]],
                            "picture": _picture(word.pictures[0]) if word.pictures else None,
                            "audio": voice(course, word.in_target_language[0]),
                        }
                        for word in skill.words
                    ],
                    "phrases": [
                        {
                            "eo": _clean(phrase.in_target_language[0]),
                            "de": _clean(phrase.in_source_language[0]),
                            "audio": voice(course, phrase.in_target_language[0]),
                        }
                        for phrase in skill.phrases
                    ],
                }
            )
    return result
