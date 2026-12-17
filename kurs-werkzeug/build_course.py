# -*- coding: utf-8 -*-
"""Erzeugt den LibreLingo-YAML-Kurs aus course_data.py + intros.py.

Aufruf: python build_course.py <zielordner>
Prueft dabei, ob jedes Wort aus Saetzen/Uebersetzungen im Mini-Woerterbuch steht.
"""
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from course_data import DE, EO, MODULES  # noqa: E402
from intros import INTROS  # noqa: E402
from gespraeche import GESPRAECHE  # noqa: E402

TOKEN_STRIP = re.compile(r"^[^\w']+|[^\w']+$")


def tokens(text):
    out = []
    for raw in text.split():
        t = TOKEN_STRIP.sub("", raw)
        if t:
            out.append(t)
    return out


class Dumper(yaml.SafeDumper):
    pass


def _str_presenter(dumper, data):
    if "\n" in data:
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="|")
    return dumper.represent_scalar("tag:yaml.org,2002:str", data)


Dumper.add_representer(str, _str_presenter)


def dump(data, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        yaml.dump(data, f, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=1000)


def main(target):
    target = Path(target)
    defined_eo, defined_de = set(), set()
    missing = []
    used_ids = set()

    course = {
        "Course": {
            "Language": {"Name": "Esperanto", "IETF BCP 47": "eo"},
            "For speakers of": {"Name": "Deutsch", "IETF BCP 47": "de"},
            "License": {
                "Name": "Attribution-ShareAlike 4.0 International",
                "Short name": "CC BY-SA 4.0",
                "Link": "https://creativecommons.org/licenses/by-sa/4.0/legalcode",
            },
            "Repository": "https://github.com/kantord/LibreLingo",
            "Special characters": ["ĉ", "ĝ", "ĥ", "ĵ", "ŝ", "ŭ"],
        },
        "Modules": [m["dir"] for m in MODULES],
        # LibreLingo vergleicht hier mit dem String "True"
        "Settings": {"Audio": {"Enabled": "True"}},
    }
    dump(course, target / "course.yaml")

    stats = []
    for module in MODULES:
        mdir = target / module["dir"]
        dump(
            {"Module": {"Name": module["name"]}, "Skills": [s["file"] + ".yaml" for s in module["skills"]]},
            mdir / "module.yaml",
        )
        for skill in module["skills"]:
            skill_id = skill["id"]
            if skill_id in used_ids:
                sys.exit(f"Lektions-id {skill_id} ist doppelt vergeben ({skill['file']})")
            used_ids.add(skill_id)
            # benoetigte Woerter sammeln (Reihenfolge erhalten)
            need_eo, need_de = [], []
            for w in skill["words"]:
                need_de += tokens(w["de"])
            for p in skill["phrases"]:
                need_eo += tokens(p["eo"])
                need_de += tokens(p["de"])
            gespraech = GESPRAECHE.get(skill["file"])
            if gespraech:
                for z in gespraech["zeilen"]:
                    if z["wer"] not in gespraech["personen"]:
                        sys.exit(f"Gespräch {skill['file']}: unbekannte Person {z['wer']}")
                    if z["falsch"] and len(z["falsch"]) != 2:
                        sys.exit(f"Gespräch {skill['file']}: genau zwei falsche Antworten nötig ({z['eo']})")
                    need_eo += tokens(z["eo"])
                    for f in z["falsch"]:
                        need_eo += tokens(f)
            mini_eo, mini_de = [], []
            for t in need_eo:
                k = t.lower()
                if k in defined_eo:
                    continue
                if k not in EO:
                    missing.append(("EO", skill["file"], t))
                    continue
                defined_eo.add(k)
                mini_eo.append({t: EO[k]})
            for t in need_de:
                k = t.lower()
                if k in defined_de:
                    continue
                if k not in DE:
                    missing.append(("DE", skill["file"], t))
                    continue
                defined_de.add(k)
                mini_de.append({t: DE[k]})

            words_yaml = []
            for w in skill["words"]:
                entry = {"Word": w["eo"]}
                if w["syn"]:
                    entry["Synonyms"] = w["syn"]
                entry["Translation"] = w["de"]
                if w["also"]:
                    entry["Also accepted"] = w["also"]
                if w["img"]:
                    entry["Images"] = [w["img"]] * 3
                words_yaml.append(entry)

            phrases_yaml = []
            for p in skill["phrases"]:
                entry = {"Phrase": p["eo"]}
                if p["alt_eo"]:
                    entry["Alternative versions"] = p["alt_eo"]
                entry["Translation"] = p["de"]
                if p["alt_de"]:
                    entry["Alternative translations"] = p["alt_de"]
                phrases_yaml.append(entry)

            thumbs = [w["img"] for w in skill["words"] if w["img"]][:3]
            skill_doc = {
                "Skill": {"Name": skill["name"], "Id": skill_id},
            }
            if thumbs:
                skill_doc["Skill"]["Thumbnails"] = thumbs
            skill_doc["New words"] = words_yaml
            skill_doc["Phrases"] = phrases_yaml
            skill_doc["Mini-dictionary"] = {"Esperanto": mini_eo, "Deutsch": mini_de}
            if gespraech:
                # Verda Stelo: Wechselgespraech (vom Export in die App uebernommen)
                skill_doc["Gespräch"] = {
                    "Titel": gespraech["titel"],
                    "Personen": dict(gespraech["personen"]),
                    "Zeilen": [
                        {"Wer": z["wer"], "Esperanto": z["eo"], "Deutsch": z["de"],
                         **({"Falsche Antworten": z["falsch"]} if z["falsch"] else {})}
                        for z in gespraech["zeilen"]
                    ],
                }
            dump(skill_doc, mdir / "skills" / (skill["file"] + ".yaml"))

            intro = INTROS.get(skill["file"])
            if intro:
                (mdir / "skills" / (skill["file"] + ".md")).write_text(intro.strip() + "\n", encoding="utf-8")
            stats.append((module["name"], skill["name"], len(skill["words"]), len(skill["phrases"])))
            if not gespraech:
                print("Hinweis: kein Gespräch für", skill["file"])

    for s in stats:
        print("%-16s %-24s Wörter=%2d Sätze=%2d" % s)
    print("Lektionen:", len(stats), " Wörter:", sum(s[2] for s in stats), " Sätze:", sum(s[3] for s in stats))
    unbenutzt = set(GESPRAECHE) - {s["file"] for m in MODULES for s in m["skills"]}
    if unbenutzt:
        sys.exit("Gespräche ohne Lektion: " + ", ".join(sorted(unbenutzt)))
    if missing:
        print("\nFEHLENDE WÖRTERBUCH-EINTRÄGE:")
        for m in missing:
            print("  ", m)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "course")
