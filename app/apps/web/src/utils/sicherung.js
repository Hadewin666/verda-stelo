// Lernstand sichern und auf ein anderes Geraet uebertragen.
//
// Beim Laden wird zusammengefuehrt, nicht ueberschrieben: Was hier schon gelernt
// wurde, bleibt erhalten, und dieselbe Datei zweimal zu laden aendert nichts.
import db from "../db/db"
import { dayKey } from "../daily"
import { mischeWoerter, STORAGE_KEY as ALIVO } from "../alivo"
import { loadJSON } from "./storage"

export const KENNUNG = "verda-stelo-lernstand"
const FASSUNG = 1

const TAGE = "esperanto-tagesziel"
const STATISTIK = "verdastelo-statistik"
const STERNE = "verdastelo-sterne"
const SPIELE = "verdastelo-spiele"
const GESEHEN = "verdastelo-gesehen"
const EINSTELLUNGEN = "verdastelo-einstellungen"
const SCHLUESSEL = [TAGE, STATISTIK, STERNE, SPIELE, GESEHEN, ALIVO, EINSTELLUNGEN]

// Bei diesen Spielen ist ein kleinerer Wert besser (Zuege)
const WENIGER_IST_BESSER = new Set(["memory"])

const istObjekt = (wert) =>
  Boolean(wert) && typeof wert === "object" && !Array.isArray(wert)
const objekt = (wert) => (istObjekt(wert) ? wert : {})
const zahl = (wert) => (Number.isFinite(wert) && wert > 0 ? wert : 0)
const text = (wert) => (typeof wert === "string" ? wert : "")

// Beide Objekte vereinen; mische(a, b) bekommt je Schluessel beide Eintraege
const vereine = (a, b, mische) => {
  const links = objekt(a)
  const rechts = objekt(b)
  return Object.fromEntries(
    [...new Set([...Object.keys(links), ...Object.keys(rechts)])].map((key) => [
      key,
      mische(links[key], rechts[key], key),
    ])
  )
}
const groesste = (a, b) => Math.max(zahl(a), zahl(b))

export const mischeUebungen = (hier, dort) => {
  const nachZeit = new Map()
  ;[...(Array.isArray(dort) ? dort : []), ...(Array.isArray(hier) ? hier : [])]
    .filter((eintrag) => istObjekt(eintrag) && zahl(eintrag.at))
    .forEach(({ at, correct, incorrect, skipped }) => {
      const uebung = { at, skipped: zahl(skipped) }
      // Fehlt "correct" (alte Eintraege), zaehlt die Uebung als geschafft
      if (Number.isFinite(correct)) uebung.correct = zahl(correct)
      if (Number.isFinite(incorrect)) uebung.incorrect = zahl(incorrect)
      nachZeit.set(at, uebung)
    })
  return [...nachZeit.values()].sort((a, b) => a.at - b.at)
}

const mischeTage = (hier, dort) => ({
  goal: zahl(objekt(hier).goal) || zahl(objekt(dort).goal) || 2,
  days: vereine(objekt(hier).days, objekt(dort).days, groesste),
})

const mischeStatistik = (hier, dort) => {
  const days = vereine(objekt(hier).days, objekt(dort).days, (a, b) => {
    // Den Tag mit mehr Antworten nehmen, damit richtig/gesamt zusammenpassen
    const mehr = zahl(objekt(b).answers) > zahl(objekt(a).answers) ? b : a
    return { answers: zahl(objekt(mehr).answers), right: zahl(objekt(mehr).right) }
  })
  const items = vereine(objekt(hier).items, objekt(dort).items, (a, b) => {
    const summe = (e) => zahl(objekt(e).right) + zahl(objekt(e).wrong)
    const mehr = objekt(summe(b) > summe(a) ? b : a)
    return {
      eo: text(mehr.eo),
      de: text(mehr.de),
      right: zahl(mehr.right),
      wrong: zahl(mehr.wrong),
      last: groesste(objekt(a).last, objekt(b).last),
    }
  })
  const summe = (feld) =>
    Object.values(days).reduce((bisher, tag) => bisher + tag[feld], 0)
  return { items, days, answers: summe("answers"), right: summe("right") }
}

const mischeSterne = (hier, dort) =>
  vereine(hier, dort, (a, b) => {
    const links = objekt(a)
    const rechts = objekt(b)
    const neuer = zahl(rechts.at) > zahl(links.at) ? rechts : links
    return {
      best: Math.min(3, groesste(links.best, rechts.best)),
      last: Math.min(3, zahl(neuer.last)),
      tries: groesste(links.tries, rechts.tries),
      at: zahl(neuer.at),
    }
  })

const mischeSpiele = (hier, dort) =>
  vereine(hier, dort, (a, b, spiel) => {
    const werte = [objekt(a).best, objekt(b).best].filter(Number.isFinite)
    const beste = WENIGER_IST_BESSER.has(spiel) ? Math.min : Math.max
    return {
      best: werte.length ? beste(...werte) : null,
      played: groesste(objekt(a).played, objekt(b).played),
    }
  })

const mischeGesehen = (hier, dort) =>
  vereine(hier, dort, (a, b) => vereine(a, b, groesste))

// Zwei Lernstaende (Aufbau wie in der Datei) zusammenfuehren
export const mische = (hier, dort) => {
  const a = objekt(hier.speicher)
  const b = objekt(dort.speicher)
  const neu = Object.keys(objekt(hier.uebungen)).length === 0
  // Auf einem unbenutzten Geraet kommen auch Tagesziel und Einstellungen mit
  const [vorrang, sonst] = neu ? [b, a] : [a, b]
  return {
    uebungen: vereine(hier.uebungen, dort.uebungen, mischeUebungen),
    speicher: {
      [TAGE]: mischeTage(vorrang[TAGE], sonst[TAGE]),
      [STATISTIK]: mischeStatistik(a[STATISTIK], b[STATISTIK]),
      [STERNE]: mischeSterne(a[STERNE], b[STERNE]),
      [SPIELE]: mischeSpiele(a[SPIELE], b[SPIELE]),
      [GESEHEN]: mischeGesehen(a[GESEHEN], b[GESEHEN]),
      [ALIVO]: mischeWoerter(a[ALIVO], b[ALIVO]),
      [EINSTELLUNGEN]: {
        ...objekt(sonst[EINSTELLUNGEN]),
        ...objekt(vorrang[EINSTELLUNGEN]),
      },
    },
  }
}

const PRAEFIX = "skills/"

const sammle = async () => {
  const { rows } = await db.allDocs({
    include_docs: true,
    startkey: PRAEFIX,
    endkey: `${PRAEFIX}\ufff0`,
  })
  return {
    uebungen: Object.fromEntries(
      rows.map(({ doc }) => [doc._id.slice(PRAEFIX.length), doc.practiced || []])
    ),
    speicher: Object.fromEntries(
      SCHLUESSEL.map((key) => [key, loadJSON(key, {})])
    ),
  }
}

export const erstelleSicherung = async () => ({
  name: `verda-stelo-lernstand-${dayKey()}.json`,
  inhalt: JSON.stringify({
    art: KENNUNG,
    fassung: FASSUNG,
    erstellt: new Date().toISOString(),
    ...(await sammle()),
  }),
})

// Liest den Text einer Sicherung; wirft einen Fehler mit deutscher Meldung
export const liesSicherung = (rohtext) => {
  let daten
  try {
    daten = JSON.parse(rohtext)
  } catch {
    daten = null
  }
  if (!istObjekt(daten) || daten.art !== KENNUNG || !istObjekt(daten.uebungen)) {
    throw new Error("Das ist keine Lernstand-Datei von Verda Stelo.")
  }
  if (!(daten.fassung <= FASSUNG)) {
    throw new Error(
      "Die Datei kommt aus einer neueren Version. Bitte zuerst die App aktualisieren."
    )
  }
  return daten
}

// Danach muss die Seite neu geladen werden, damit alle Anzeigen stimmen
export const ladeSicherung = async (rohtext) => {
  const daten = liesSicherung(rohtext)
  const ergebnis = mische(await sammle(), daten)
  await Promise.all(
    Object.entries(ergebnis.uebungen).map(async ([id, practiced]) => {
      const _id = PRAEFIX + id
      const alt = await db.get(_id).catch((fehler) => {
        if (fehler.status === 404) return { _id }
        throw fehler
      })
      await db.put({ ...alt, practiced })
    })
  )
  Object.entries(ergebnis.speicher).forEach(([key, wert]) =>
    window.localStorage.setItem(key, JSON.stringify(wert))
  )
  return Object.values(ergebnis.uebungen).filter((liste) => liste.length).length
}
