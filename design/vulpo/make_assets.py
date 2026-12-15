#!/usr/bin/env python3
"""Erzeugt alle Vulpo-Bilder der App aus den beiden Uebersichtsbildern.

    python3 design/vulpo/make_assets.py

Braucht Pillow, numpy und opencv-python (pip install pillow numpy opencv-python).
Schreibt:
  app/apps/web/static/images/vulpo/*.webp      Posen, Held, Logo
  app/apps/web/static/{logo-*.png,favicon.png,apple-touch-icon.png}
  android/app/src/main/res/mipmap-*/ic_launcher*.png
  fastlane/metadata/android/*/images/{icon.png,featureGraphic.png}
"""
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

HIER = Path(__file__).resolve().parent
REPO = HIER.parents[1]
POSEN_BILD = HIER / "vulpo-posen.png"
UEBERSICHT = HIER / "vulpo-uebersicht.png"
WEB = REPO / "app" / "apps" / "web" / "static"
RES = REPO / "android" / "app" / "src" / "main" / "res"
FASTLANE = REPO / "fastlane" / "metadata" / "android"

# Reihenfolge der Figuren im Posen-Bild (zeilenweise von links nach rechts)
POSEN = [
    "stehen", "stolz", "sitzen", "daumen", "jubeln",
    "lesen", "denken", "liegen", "stern", "traurig",
    "fliegen", "ruecken", "fahne", "zeigen", "schlafen",
]
MAX_HOEHE = 420

# Farben des App-Icons (Verlauf hellgruen -> esperantogruen)
GRUEN_HELL = np.array([142, 199, 74])
GRUEN_DUNKEL = np.array([22, 110, 58])


def posen_ausschneiden():
    bild = Image.open(POSEN_BILD).convert("RGBA")
    arr = np.array(bild)
    maske = (arr[:, :, 3] > 30).astype(np.uint8)
    maske = cv2.morphologyEx(
        maske, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    )
    n, lab, st, _ = cv2.connectedComponentsWithStats(maske)
    gross = [i for i in range(1, n) if st[i][4] > 8000]
    klein = [i for i in range(1, n) if 30 < st[i][4] <= 8000]

    # Kleine Teile (Fragezeichen, zzz, Funkeln) der naechsten Figur zuordnen
    gruppen = {i: [i] for i in gross}
    for k in klein:
        x, y, w, h, _ = st[k]
        cx, cy = x + w / 2, y + h / 2

        def abstand(i):
            bx, by, bw, bh, _ = st[i]
            dx = max(bx - cx, 0, cx - (bx + bw))
            dy = max(by - cy, 0, cy - (by + bh))
            return math.hypot(dx, dy)

        naechste = min(gross, key=abstand)
        if abstand(naechste) < 90:
            gruppen[naechste].append(k)

    def zeile_spalte(i):
        x, y, w, h, _ = st[i]
        return (int((y + h / 2) // 340), x)

    reihenfolge = sorted(gross, key=zeile_spalte)
    assert len(reihenfolge) == len(POSEN), f"{len(reihenfolge)} Figuren gefunden"
    posen = {}
    for name, i in zip(POSEN, reihenfolge):
        teil = np.isin(lab, gruppen[i])
        out = arr.copy()
        out[:, :, 3] = np.where(teil, arr[:, :, 3], 0)
        figur = Image.fromarray(out)
        posen[name] = figur.crop(figur.getbbox())
    return posen


def webp(bild, pfad, max_hoehe=MAX_HOEHE):
    bild = bild.copy()
    if bild.height > max_hoehe:
        bild = bild.resize(
            (round(bild.width * max_hoehe / bild.height), max_hoehe), Image.LANCZOS
        )
    pfad.parent.mkdir(parents=True, exist_ok=True)
    bild.save(pfad, "WEBP", quality=88, method=6)


def verlauf(groesse):
    y, x = np.mgrid[0:groesse, 0:groesse]
    t = np.clip((x * 0.35 + y * 0.9) / (groesse * 1.25), 0, 1)[..., None]
    rgb = (GRUEN_HELL + (GRUEN_DUNKEL - GRUEN_HELL) * t).astype(np.uint8)
    alpha = np.full((groesse, groesse), 255, np.uint8)
    return Image.fromarray(np.dstack([rgb, alpha]), "RGBA")


def stern_umriss(zeichnung, cx, cy, r, breite):
    punkte = []
    for k in range(10):
        winkel = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        punkte.append((cx + rr * math.cos(winkel), cy + rr * math.sin(winkel)))
    zeichnung.line(punkte + [punkte[0]], fill=(255, 255, 255, 240), width=breite, joint="curve")


def icon_ebenen(s, figur):
    "Hintergrund und Vordergrund eines adaptiven Icons (108dp = s Pixel)"
    hintergrund = verlauf(s)
    stern_umriss(ImageDraw.Draw(hintergrund), s * 0.255, s * 0.585, s * 0.05, max(2, round(s / 86)))
    w, h = figur.size
    buste = figur.crop((0, 0, w, int(h * 0.60)))
    buste = buste.crop(buste.getbbox())
    zielhoehe = int(s * 0.60)
    buste = buste.resize((round(buste.width * zielhoehe / buste.height), zielhoehe), Image.LANCZOS)
    vordergrund = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    vordergrund.alpha_composite(
        buste, ((s - buste.width) // 2 + int(s * 0.07), int(s * 0.875) - buste.height)
    )
    return hintergrund, vordergrund


def sichtbarer_teil(s, figur, rund=True):
    "Was der Nutzer vom Icon sieht (innere 72dp), optional mit runden Ecken"
    hg, vg = icon_ebenen(s * 3 // 2, figur)
    voll = hg.copy()
    voll.alpha_composite(vg)
    rand = (s * 3 // 2 - s) // 2
    bild = voll.crop((rand, rand, rand + s, rand + s))
    if rund:
        maske = Image.new("L", (s, s), 0)
        ImageDraw.Draw(maske).rounded_rectangle((0, 0, s - 1, s - 1), radius=s * 0.22, fill=255)
        bild.putalpha(maske)
    return bild


def main():
    posen = posen_ausschneiden()
    for name, figur in posen.items():
        webp(figur, WEB / "images" / "vulpo" / f"{name}.webp")

    uebersicht = Image.open(UEBERSICHT).convert("RGBA")
    held = uebersicht.crop((32, 18, 726, 749))
    webp(held, WEB / "images" / "vulpo" / "held.webp", 520)
    logo = uebersicht.crop((730, 430, 1216, 671))
    logo = logo.crop(logo.getbbox())
    webp(logo, WEB / "images" / "vulpo" / "logo.webp", 240)

    figur = posen["daumen"]
    # Android: adaptives Icon (108dp) und klassisches Icon (48dp)
    for ordner, faktor in (("mdpi", 1), ("hdpi", 1.5), ("xhdpi", 2), ("xxhdpi", 3), ("xxxhdpi", 4)):
        hg, vg = icon_ebenen(round(108 * faktor), figur)
        hg.save(RES / f"mipmap-{ordner}" / "ic_launcher_background.png")
        vg.save(RES / f"mipmap-{ordner}" / "ic_launcher_foreground.png")
        sichtbarer_teil(round(48 * faktor), figur).save(RES / f"mipmap-{ordner}" / "ic_launcher.png")

    # Web-App (PWA), Favicon, Apple
    sichtbarer_teil(192, figur).save(WEB / "logo-192.png")
    sichtbarer_teil(512, figur).save(WEB / "logo-512.png")
    hg, vg = icon_ebenen(512, figur)
    maskierbar = hg.copy()
    maskierbar.alpha_composite(vg)
    maskierbar.save(WEB / "logo-maskable-512.png")
    sichtbarer_teil(180, figur, rund=False).convert("RGB").save(WEB / "apple-touch-icon.png")
    sichtbarer_teil(64, figur).save(WEB / "favicon.png")

    # Store-Grafiken
    icon512 = sichtbarer_teil(512, figur)
    titelbild = Image.new("RGBA", (1024, 500))
    y, x = np.mgrid[0:500, 0:1024]
    t = np.clip(x / 1024 * 0.8 + y / 500 * 0.2, 0, 1)[..., None]
    rgb = (np.array([250, 252, 246]) + (np.array([214, 236, 205]) - np.array([250, 252, 246])) * t)
    titelbild = Image.fromarray(np.dstack([rgb.astype(np.uint8), np.full((500, 1024), 255, np.uint8)]), "RGBA")
    logo_gross = logo.resize((round(logo.width * 470 / logo.width), round(logo.height * 470 / logo.width)), Image.LANCZOS)
    titelbild.alpha_composite(logo_gross, (40, (500 - logo_gross.height) // 2))
    held_klein = held.resize((round(held.width * 470 / held.height), 470), Image.LANCZOS)
    titelbild.alpha_composite(held_klein, (1024 - held_klein.width - 20, 15))
    for sprache in ("de-DE", "en-US"):
        ordner = FASTLANE / sprache / "images"
        icon512.save(ordner / "icon.png")
        titelbild.convert("RGB").save(ordner / "featureGraphic.png")
    print("Fertig:", len(posen), "Posen, Icons und Store-Grafiken")


if __name__ == "__main__":
    main()
