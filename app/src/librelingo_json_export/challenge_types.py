import editdistance  # type: ignore
from librelingo_types import Course, Word
from librelingo_utils import (
    clean_word,
    get_dumb_opaque_id,
    iterate_phrases,
    remove_control_characters_for_display,
)

from .dictionary import _define_words_in_sentence
from .voice import voice, voice_word

_FILE_PICTURE = __import__("re").compile(r"^[A-Za-z0-9_.-]+$")


def _picture(pic):
    "Bilddateien bekommen .jpg, Emojis bleiben wie sie sind"
    return pic + ".jpg" if _FILE_PICTURE.match(pic) else pic


def get_listening_challenge(source: Word, course: Course):
    if not course.settings.audio_settings.enabled:
        return []

    return [
        {
            "type": "listeningExercise",
            "answer": remove_control_characters_for_display(
                source.in_target_language[0]
            ),
            "meaning": remove_control_characters_for_display(
                source.in_source_language[0]
            ),
            "audio": voice(course, source.in_target_language[0]),
            "id": get_dumb_opaque_id("Word", source, "listeningExercise"),
            "priority": 1,
            "group": get_dumb_opaque_id("Group", source),
        }
    ]


def get_short_input_challenge(source: Word, course: Course):
    return [
        {
            "type": "shortInput",
            "pictures": (
                [_picture(pic) for pic in source.pictures] if source.pictures else None
            ),
            "formInTargetLanguage": [
                remove_control_characters_for_display(t)
                for t in source.in_target_language
            ],
            "phrase": _define_words_in_sentence(
                course, source.in_source_language[0], reverse=False
            ),
            "audio": voice(course, source.in_target_language[0]),
            "id": get_dumb_opaque_id("Word", source, "shortInput"),
            "priority": 1,
            "group": get_dumb_opaque_id("Group", source),
        }
    ]


def get_cards_challenge(word: Word, course: Course):
    if not word.pictures:
        # Bildkarten ergeben ohne Bild keinen Sinn
        return []
    return [
        {
            "type": "cards",
            "pictures": (
                [_picture(pic) for pic in word.pictures] if word.pictures else None
            ),
            "formInTargetLanguage": remove_control_characters_for_display(
                word.in_target_language[0]
            ),
            "meaningInSourceLanguage": remove_control_characters_for_display(
                word.in_source_language[0]
            ),
            "audio": voice(course, word.in_target_language[0]),
            "id": get_dumb_opaque_id("Word", word, "cards"),
            "priority": 0,
            "group": get_dumb_opaque_id("Group", word),
        }
    ]


def get_options_challenge(phrase, course: Course):
    return [
        {
            "type": "options",
            "formInTargetLanguage": remove_control_characters_for_display(
                phrase.in_target_language[0]
            ),
            "meaningInSourceLanguage": remove_control_characters_for_display(
                phrase.in_source_language[0]
            ),
            "audio": voice(course, phrase.in_target_language[0]),
            "id": get_dumb_opaque_id("Options", phrase, "options"),
            "priority": 0,
            "group": get_dumb_opaque_id("Group", phrase),
        }
    ]


def get_chips_from_string(phrase):
    return list(map(clean_word, phrase.split()))


def get_chips_from_phrase(get_input_texts, phrase, course: Course):
    extra_chips = []
    solution_chips = get_chips_from_string(get_input_texts(phrase)[0])

    for phrase in iterate_phrases(course):
        for variant in get_input_texts(phrase):
            for chip in get_chips_from_string(variant):
                if chip not in solution_chips:
                    extra_chips.append(chip)

    chips_already_added = set()
    deduplicated_chips = []

    for chip in extra_chips:
        if chip.lower() not in chips_already_added:
            deduplicated_chips.append(chip)
            chips_already_added.add(chip.lower())

    extra_chips = sorted(
        deduplicated_chips,
        key=lambda chip: sum(
            editdistance.eval(other_chip, chip) for other_chip in solution_chips
        ),
    )

    return solution_chips + extra_chips[0 : max(len(solution_chips) - 1, 2)]


def get_solutions_from_phrase(get_input_texts, phrase):
    return [get_chips_from_string(text) for text in get_input_texts(phrase)]


def create_chips_challenge_generator(reverse):
    def get_input_texts(phrase):
        return phrase.in_source_language if reverse else phrase.in_target_language

    def get_phrase_texts(phrase):
        return phrase.in_target_language if reverse else phrase.in_source_language

    def get_input_text(phrase):
        return get_input_texts(phrase)[0]

    def get_phrase_text(phrase):
        return get_phrase_texts(phrase)[0]

    def is_long_enough_to_have_chips(phrase):
        if len(phrase.in_source_language[0].split()) < 2:
            return False
        if len(phrase.in_target_language[0].split()) < 2:
            return False
        return True

    def get_chips_challenge(phrase, course: Course):
        if not is_long_enough_to_have_chips(phrase):
            return []

        chips = get_chips_from_phrase(get_input_texts, phrase, course)
        solution_words = {
            clean_word(word).lower()
            for text in get_input_texts(phrase)
            for word in get_chips_from_string(text)
        }
        words = _define_words_in_sentence(course, get_phrase_text(phrase), reverse)
        if reverse:
            # Der Satz oben ist Esperanto: einzelne Woerter antippbar
            for item in words:
                item["audio"] = voice_word(course, item["word"])

        return [
            {
                "type": "chips",
                "translatesToSourceLanguage": reverse,
                "phrase": words,
                "chips": chips,
                # Esperanto-Bausteine werden beim Antippen vorgelesen
                "chipAudio": (
                    {}
                    if reverse
                    else {
                        chip: voice_word(
                            course,
                            chip,
                            nebenbei=clean_word(chip).lower() not in solution_words,
                        )
                        for chip in chips
                    }
                ),
                # Der ganze Esperanto-Satz, vorgelesen nach dem Pruefen
                "audio": voice(course, phrase.in_target_language[0]),
                "solutions": get_solutions_from_phrase(get_input_texts, phrase),
                "formattedSolution": remove_control_characters_for_display(
                    get_input_text(phrase)
                ),
                "id": get_dumb_opaque_id(
                    "Chips", phrase, "reverse chips" if reverse else "chips"
                ),
                "priority": 2,
                "group": get_dumb_opaque_id("Group", phrase),
            }
        ]

    return get_chips_challenge


get_chips_challenge = create_chips_challenge_generator(False)
get_reverse_chips_challenge = create_chips_challenge_generator(True)
