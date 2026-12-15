# Vulpo – das Maskottchen von Verda Stelo

Vulpo ist ein Fuchs (Esperanto: *vulpo*) mit grünem Umhang und Esperanto-Stern.

* **Urheber:** Hadewin666
* **Entstehung:** mit einem KI-Bildgenerator erstellt
* **Lizenz:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de)

## Dateien

* `vulpo-posen.png` – 15 Posen (stehen, stolz, sitzen, daumen, jubeln, lesen,
  denken, liegen, stern, traurig, fliegen, ruecken, fahne, zeigen, schlafen)
* `vulpo-uebersicht.png` – Hauptfigur, App-Icon und Logo
* `make_assets.py` – erzeugt daraus alle Bilder der App (Posen als WebP,
  Android-Icons, Web-Icons, Store-Grafiken)

```bash
pip install pillow numpy opencv-python
python3 design/vulpo/make_assets.py
```

Neue Posen: in `vulpo-posen.png` ergänzen, den Namen in `POSEN` eintragen
(Reihenfolge zeilenweise von links nach rechts) und das Skript neu starten.
