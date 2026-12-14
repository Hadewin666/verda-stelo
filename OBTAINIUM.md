# Verda Stelo mit Obtainium installieren

[Obtainium](https://obtainium.imranr.dev/) ist eine freie App, die andere Apps direkt von ihrer Projektseite installiert und aktuell hält. Damit bekommst du jede neue Version von Verda Stelo automatisch, ganz ohne Play Store und ohne Konto.

Das Ganze dauert etwa fünf Minuten.

## 1. Obtainium installieren

* **Mit F-Droid:** in F-Droid nach „Obtainium“ suchen und installieren.
* **Ohne F-Droid:** auf [github.com/ImranR98/Obtainium/releases](https://github.com/ImranR98/Obtainium/releases) die neueste Version öffnen und die APK herunterladen. Werden mehrere angeboten, passt für fast alle aktuellen Handys die mit `arm64-v8a` im Namen.

Beim ersten Mal fragt Android, ob der Browser (bzw. F-Droid) Apps installieren darf. Das einmal erlauben.

## 2. Verda Stelo hinzufügen

### Variante A: mit einem Tipp

Öffne diesen Link **auf dem Handy**, auf dem Obtainium schon installiert ist:

👉 **[Verda Stelo zu Obtainium hinzufügen](https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/%7B%22id%22%3A%22io.github.hadewin666.verdastelo%22%2C%22url%22%3A%22https%3A%2F%2Fgithub.com%2FHadewin666%2Fverda-stelo%22%2C%22author%22%3A%22Hadewin666%22%2C%22name%22%3A%22Verda%20Stelo%22%2C%22additionalSettings%22%3A%22%7B%5C%22includePrereleases%5C%22%3Atrue%7D%22%7D)**

Obtainium öffnet sich mit einem Import-Fenster. Bestätigen, dann bei Verda Stelo auf **Installieren** tippen. Alle Einstellungen sind schon richtig gesetzt.

> Der Link läuft kurz über die Webseite von Obtainium und leitet von dort in die App weiter. Wer das nicht möchte, nimmt Variante B.

### Variante B: von Hand

1. Obtainium öffnen und unten auf **App hinzufügen** tippen.
2. Als Quell-URL eintragen:
   ```
   https://github.com/Hadewin666/verda-stelo
   ```
3. **Wichtig:** den Schalter für **Vorabversionen** einschalten (englisch „Include prereleases“). Verda Stelo ist noch in der Beta-Phase, deshalb sind alle Versionen auf GitHub als Vorabversion markiert. Ohne diesen Schalter findet Obtainium keine passende Version.
4. Auf **Hinzufügen** tippen, danach auf **Installieren**.
5. Android fragt, ob Obtainium Apps installieren darf. Erlauben und die Installation bestätigen.

## 3. Updates

Obtainium schaut regelmäßig im Hintergrund nach neuen Versionen und meldet sich per Benachrichtigung. Antippen, installieren, fertig. Dein Lernfortschritt, dein Tagesziel und deine Serie bleiben bei Updates erhalten.

Damit die Hinweise ankommen, Obtainium Benachrichtigungen erlauben (Android fragt danach beim ersten Start). Wie oft geprüft wird, lässt sich in den Einstellungen von Obtainium festlegen.

## Wenn etwas nicht klappt

**„Keine passende Version gefunden“ (englisch „No suitable release found“)**
Der Schalter für Vorabversionen ist aus. In Obtainium Verda Stelo antippen, die Einstellungen der App öffnen, Vorabversionen einschalten und speichern.

**„App nicht installiert“ oder Konflikt beim Installieren**
Auf dem Handy ist bereits eine Verda-Stelo-Version aus einer anderen Quelle, zum Beispiel eine Test-APK. Die muss einmal deinstalliert werden, bevor die Obtainium-Version passt. **Achtung:** Dabei geht der bisherige Lernfortschritt verloren.

**Später: Verda Stelo bei F-Droid**
Sobald es Verda Stelo auch bei F-Droid gibt, ist die F-Droid-Version mit einem anderen Schlüssel signiert. Am besten bleibst du dann bei einer Quelle. Ein Wechsel geht nur mit Neuinstallation.

## Rückmeldungen

Fehler gefunden, einen Fehler im Kurs entdeckt oder eine Idee? Gerne als Issue auf [github.com/Hadewin666/verda-stelo/issues](https://github.com/Hadewin666/verda-stelo/issues). Danke fürs Testen! 💚
