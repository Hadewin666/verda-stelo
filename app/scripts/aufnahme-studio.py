#!/usr/bin/env python3
"""Aufnahme-Studio: Woerter und Saetze des Kurses selbst einsprechen.

Startet einen kleinen Webserver. Im Browser (Handy oder PC) zeigt er Text fuer
Text an, du nimmst auf, hoerst nach und speicherst. Die Aufnahmen landen direkt
in kurs/aufnahmen/ und ersetzen dort die Computerstimme, sobald der GitHub-
Workflow "Sprachausgabe" sie umgewandelt hat.

Aufruf (im Repository):
    python3 app/scripts/aufnahme-studio.py            # HTTPS, fuers Handy im WLAN
    python3 app/scripts/aufnahme-studio.py --http     # nur http://localhost

Das Mikrofon geht im Browser nur ueber HTTPS oder auf localhost. Deshalb
erzeugt das Studio ein eigenes Zertifikat; der Browser warnt beim ersten Mal,
das einmal bestaetigen ("Erweitert" -> "Weiter zu ...").

Braucht nur Python 3 (ohne Zusatzpakete) und openssl.
"""
import argparse
import hmac
import json
import mimetypes
import os
import re
import secrets
import socket
import ssl
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
from sprache import AUFNAHME_ENDUNGEN, dateiname, lese_manifest  # noqa: E402

REPO = HIER.parents[1]
SPRACHE = REPO / "kurs" / "sprache"
AUFNAHMEN = REPO / "kurs" / "aufnahmen"
SEITE = HIER / "aufnahme-studio.html"
ZERT_ORDNER = Path.home() / ".cache" / "verda-stelo-studio"

MAX_GROESSE = 8 * 1024 * 1024
ENDUNG_FUER_TYP = {
    "audio/webm": ".webm",
    "audio/ogg": ".ogg",
    "audio/mp4": ".m4a",
    "audio/aac": ".m4a",
    "audio/x-m4a": ".m4a",
    "audio/wav": ".wav",
    "audio/x-wav": ".wav",
    "audio/mpeg": ".mp3",
}
TYP_FUER_ENDUNG = {
    ".webm": "audio/webm", ".ogg": "audio/ogg", ".opus": "audio/ogg",
    ".m4a": "audio/mp4", ".wav": "audio/wav", ".mp3": "audio/mpeg",
    ".flac": "audio/flac",
}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*(?:--[0-9])?$")
AUDIO_ID = re.compile(r"^[0-9a-f]{64}$")

TOKEN = secrets.token_urlsafe(12)
COOKIE = "verdastelo_studio"


# --- Daten -------------------------------------------------------------------

def texte():
    "Alle einzusprechenden Texte in Kurs-Reihenfolge, gleiche Dateinamen zusammengefasst"
    eintraege, nach_slug = [], {}
    for zeile in lese_manifest(SPRACHE):
        text = zeile.get("text", "")
        stimme = int(zeile.get("stimme") or 1)
        slug = dateiname(text, stimme)
        if not slug:
            continue
        if slug not in nach_slug:
            eintrag = {
                "slug": slug,
                "text": text,
                "stimme": stimme,
                "nr": int(zeile.get("nr") or 0),
                "lektion": zeile.get("lektion") or "Ohne Lektion",
                "ids": [],
            }
            nach_slug[slug] = eintrag
            eintraege.append(eintrag)
        nach_slug[slug]["ids"].append(zeile["id"])
    aufnahmen = vorhandene_aufnahmen()
    for eintrag in eintraege:
        eintrag["aufnahme"] = aufnahmen.get(eintrag["slug"], {}).get("name")
        eintrag["vorlage"] = next(
            (i for i in eintrag["ids"] if (SPRACHE / f"{i}.mp3").exists()), None
        )
    return eintraege


def vorhandene_aufnahmen():
    gefunden = {}
    if AUFNAHMEN.is_dir():
        for datei in AUFNAHMEN.iterdir():
            if datei.suffix.lower() in AUFNAHME_ENDUNGEN:
                gefunden[datei.stem] = {"name": datei.name, "pfad": datei}
    return gefunden


def git(*args, timeout=120):
    lauf = subprocess.run(
        ["git", *args], cwd=REPO, capture_output=True, text=True, timeout=timeout
    )
    return lauf.returncode, (lauf.stdout + lauf.stderr).strip()


def nicht_hochgeladen():
    "Aufnahmen, die noch nicht committet sind"
    code, ausgabe = git("status", "--porcelain", "--untracked-files=all", "--", "kurs/aufnahmen", timeout=20)
    if code != 0:
        return None
    return sum(
        1 for zeile in ausgabe.splitlines()
        if Path(zeile[3:].strip('"')).suffix.lower() in AUFNAHME_ENDUNGEN
    )


def hochladen():
    "Aufnahmen committen und zu GitHub schicken"
    protokoll = []

    def schritt(*args):
        code, ausgabe = git(*args)
        protokoll.append(f"$ git {' '.join(args)}\n{ausgabe}".strip())
        return code

    if schritt("add", "--all", "--", "kurs/aufnahmen") != 0:
        return False, protokoll
    code, geaendert = git("diff", "--cached", "--name-only", "--", "kurs/aufnahmen")
    anzahl = len([z for z in geaendert.splitlines() if z.strip()])
    if anzahl == 0:
        protokoll.append("Keine neuen Aufnahmen zum Hochladen.")
        return True, protokoll
    nachricht = f"Aufnahmen: {anzahl} {'Datei' if anzahl == 1 else 'Dateien'}"
    if schritt("commit", "-m", nachricht, "--", "kurs/aufnahmen") != 0:
        return False, protokoll
    if schritt("pull", "--rebase", "--autostash") != 0:
        return False, protokoll
    if schritt("push") != 0:
        return False, protokoll
    protokoll.append(
        "Fertig. GitHub wandelt die Aufnahmen jetzt um (Workflow 'Sprachausgabe'). "
        "Danach auf dem Pi einmal 'git pull'."
    )
    return True, protokoll


# --- Webserver -----------------------------------------------------------------

class Studio(BaseHTTPRequestHandler):
    server_version = "VerdaSteloStudio/1.0"

    def log_message(self, fmt, *args):
        if os.environ.get("STUDIO_LOG"):
            super().log_message(fmt, *args)

    # Hilfsfunktionen
    def senden(self, status, daten=b"", typ="text/plain; charset=utf-8", kopf=None):
        if isinstance(daten, str):
            daten = daten.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", typ)
        self.send_header("Content-Length", str(len(daten)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for name, wert in (kopf or {}).items():
            self.send_header(name, wert)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(daten)

    def json(self, status, objekt):
        self.senden(status, json.dumps(objekt, ensure_ascii=False), "application/json; charset=utf-8")

    def angemeldet(self):
        for teil in (self.headers.get("Cookie") or "").split(";"):
            name, _, wert = teil.strip().partition("=")
            if name == COOKIE and hmac.compare_digest(wert, TOKEN):
                return True
        return False

    def datei(self, pfad, typ):
        self.senden(200, pfad.read_bytes(), typ)

    # Anfragen
    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            token = parse_qs(url.query).get("t", [""])[0]
            if token and hmac.compare_digest(token, TOKEN):
                sicher = "; Secure" if self.server.https else ""
                self.senden(303, "", kopf={
                    "Location": "/",
                    "Set-Cookie": f"{COOKIE}={TOKEN}; Path=/; HttpOnly; SameSite=Strict{sicher}",
                })
                return
            if not self.angemeldet():
                self.senden(403, "Bitte den Link mit ?t=... aus dem Terminal oeffnen.")
                return
            self.datei(SEITE, "text/html; charset=utf-8")
            return
        if not self.angemeldet():
            self.senden(403, "Nicht angemeldet")
            return
        if url.path == "/api/texte":
            self.json(200, {"texte": texte(), "offen": nicht_hochgeladen()})
        elif url.path.startswith("/vorlage/"):
            audio_id = url.path[len("/vorlage/"):].removesuffix(".mp3")
            pfad = SPRACHE / f"{audio_id}.mp3"
            if AUDIO_ID.match(audio_id) and pfad.exists():
                self.datei(pfad, "audio/mpeg")
            else:
                self.senden(404, "Keine Vorlage")
        elif url.path.startswith("/aufnahme/"):
            slug = url.path[len("/aufnahme/"):]
            eintrag = vorhandene_aufnahmen().get(slug) if SLUG.match(slug) else None
            if eintrag:
                typ = TYP_FUER_ENDUNG.get(eintrag["pfad"].suffix.lower(), "application/octet-stream")
                self.datei(eintrag["pfad"], typ)
            else:
                self.senden(404, "Keine Aufnahme")
        else:
            self.senden(404, "Nicht gefunden")

    do_HEAD = do_GET

    def bekannter_slug(self, slug):
        return SLUG.match(slug) and any(t["slug"] == slug for t in texte())

    def do_PUT(self):
        if not self.angemeldet():
            self.senden(403, "Nicht angemeldet")
            return
        url = urlparse(self.path)
        slug = url.path[len("/api/aufnahme/"):] if url.path.startswith("/api/aufnahme/") else ""
        if not self.bekannter_slug(slug):
            self.senden(404, "Unbekannter Text")
            return
        typ = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        endung = ENDUNG_FUER_TYP.get(typ)
        laenge = int(self.headers.get("Content-Length") or 0)
        if not endung or not 0 < laenge <= MAX_GROESSE:
            self.senden(400, "Ungueltige Aufnahme")
            return
        daten = self.rfile.read(laenge)
        AUFNAHMEN.mkdir(parents=True, exist_ok=True)
        ziel = AUFNAHMEN / f"{slug}{endung}"
        tmp = AUFNAHMEN / f".{slug}{endung}.tmp"
        tmp.write_bytes(daten)
        for alt in AUFNAHMEN.glob(f"{slug}.*"):
            if alt.suffix.lower() in AUFNAHME_ENDUNGEN and alt != ziel:
                alt.unlink()
        tmp.replace(ziel)
        self.json(200, {"ok": True, "aufnahme": ziel.name, "offen": nicht_hochgeladen()})

    def do_DELETE(self):
        if not self.angemeldet():
            self.senden(403, "Nicht angemeldet")
            return
        url = urlparse(self.path)
        slug = url.path[len("/api/aufnahme/"):] if url.path.startswith("/api/aufnahme/") else ""
        eintrag = vorhandene_aufnahmen().get(slug) if SLUG.match(slug) else None
        if not eintrag:
            self.senden(404, "Keine Aufnahme")
            return
        eintrag["pfad"].unlink()
        self.json(200, {"ok": True, "offen": nicht_hochgeladen()})

    def do_POST(self):
        if not self.angemeldet():
            self.senden(403, "Nicht angemeldet")
            return
        if urlparse(self.path).path != "/api/hochladen":
            self.senden(404, "Nicht gefunden")
            return
        try:
            ok, protokoll = hochladen()
        except subprocess.TimeoutExpired:
            ok, protokoll = False, ["Zeitueberschreitung bei git"]
        self.json(200, {"ok": ok, "protokoll": "\n\n".join(protokoll), "offen": nicht_hochgeladen()})


# --- Start ---------------------------------------------------------------------

def lan_adresse():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # es wird nichts gesendet
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def zertifikat(adresse):
    "Eigenes Zertifikat (einmalig erzeugt, 10 Jahre gueltig)"
    ZERT_ORDNER.mkdir(parents=True, exist_ok=True)
    zert, schluessel = ZERT_ORDNER / "cert.pem", ZERT_ORDNER / "key.pem"
    namen = ZERT_ORDNER / "namen.txt"
    san = f"DNS:localhost,DNS:{socket.gethostname()},IP:127.0.0.1,IP:{adresse}"
    if not (zert.exists() and schluessel.exists() and namen.exists() and namen.read_text() == san):
        subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "3650",
             "-subj", "/CN=Verda Stelo Aufnahme-Studio",
             "-addext", f"subjectAltName={san}",
             "-keyout", str(schluessel), "-out", str(zert)],
            check=True, capture_output=True,
        )
        schluessel.chmod(0o600)
        namen.write_text(san)
    return zert, schluessel


def main():
    parser = argparse.ArgumentParser(description="Aufnahme-Studio fuer Verda Stelo")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--http", action="store_true",
                        help="ohne HTTPS (Mikrofon geht dann nur ueber http://localhost)")
    args = parser.parse_args()

    if not (SPRACHE / "sprache.tsv").exists():
        sys.exit(f"{SPRACHE / 'sprache.tsv'} fehlt. Bitte im Repository starten (git pull?).")
    AUFNAHMEN.mkdir(parents=True, exist_ok=True)

    adresse = lan_adresse()
    server = ThreadingHTTPServer(("0.0.0.0", args.port), Studio)
    server.https = not args.http
    if server.https:
        try:
            zert, schluessel = zertifikat(adresse)
        except (OSError, subprocess.CalledProcessError) as fehler:
            sys.exit(f"Zertifikat konnte nicht erzeugt werden ({fehler}). Ist openssl installiert?")
        kontext = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        kontext.load_cert_chain(zert, schluessel)
        server.socket = kontext.wrap_socket(server.socket, server_side=True)

    anzahl = len(texte())
    fertig = len(vorhandene_aufnahmen())
    schema = "https" if server.https else "http"
    print(f"\n🎙️  Verda Stelo Aufnahme-Studio  ({fertig} von {anzahl} Texten aufgenommen)\n")
    if server.https:
        print(f"   Im WLAN (Handy/PC):  {schema}://{adresse}:{args.port}/?t={TOKEN}")
    print(f"   Auf diesem Rechner:  {schema}://localhost:{args.port}/?t={TOKEN}\n")
    if server.https:
        print("   Beim ersten Öffnen warnt der Browser vor dem Zertifikat:")
        print("   „Erweitert“ → „Weiter zu …“ antippen. Das ist hier in Ordnung.\n")
    print("   Beenden mit Strg+C\n", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStudio beendet.")


if __name__ == "__main__":
    main()
