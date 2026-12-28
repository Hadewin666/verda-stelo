// Woerter mit der App "Alivo" auf demselben Handy teilen (nur Android-App).
//
// Ausgetauscht wird ein JSON-Array: [{ eo, de, stufe (1-5), zuletzt (ms) }].
// Verda Stelo schickt, was hier gelernt wurde. Was von Alivo kommt, liegt
// getrennt vom eigenen Lernstand: Tagesziel, Serie und Statistik bleiben gleich.
import { get, writable } from "svelte/store"
import { get_wordlist } from "./course-client"
import { learnStats } from "./learnStats"
import { loadJSON, saveJSON } from "./utils/storage"

export const STORAGE_KEY = "verdastelo-alivo"
const KURS = "esperanto-de"

export const schluessel = (eo) => eo.normalize("NFC").toLowerCase()

const alsStufe = (wert) => Math.min(5, Math.max(1, Math.round(wert) || 1))

const pruefeWort = (wort) => {
  if (!wort || typeof wort.eo !== "string" || typeof wort.de !== "string") return null
  const eo = wort.eo.normalize("NFC").trim()
  const de = wort.de.trim()
  if (!eo || !de || /\s/.test(eo) || eo.length > 60 || de.length > 200) return null
  return {
    eo,
    de,
    stufe: alsStufe(wort.stufe),
    zuletzt: Number.isFinite(wort.zuletzt) && wort.zuletzt > 0 ? wort.zuletzt : 0,
  }
}

// Fehlende Woerter kommen dazu, Stufen steigen hoechstens, nichts wird geloescht
export const mischeWoerter = (hier, dort) => {
  const ergebnis = {}
  ;[...Object.values(hier || {}), ...Object.values(dort || {})].forEach((roh) => {
    const wort = pruefeWort(roh)
    if (!wort) return
    const key = schluessel(wort.eo)
    const alt = ergebnis[key]
    ergebnis[key] = alt
      ? {
          ...alt,
          stufe: Math.max(alt.stufe, wort.stufe),
          zuletzt: Math.max(alt.zuletzt, wort.zuletzt),
        }
      : wort
  })
  return ergebnis
}

export const alivoWoerter = writable(mischeWoerter(loadJSON(STORAGE_KEY, {}), {}))
alivoWoerter.subscribe((state) => saveJSON(STORAGE_KEY, state))

// Gelernte Einzelwoerter des Kurses in Grundform (ohne estas, estis, estos)
export const eigeneWoerter = (stats = get(learnStats), lektionen = get_wordlist(KURS)) =>
  lektionen
    .flatMap(({ words }) => words)
    .filter(({ eo }) => !/\s/.test(eo) && !/..[aiou]s$/.test(eo))
    .map(({ eo, de }) => {
      const item = stats.items[eo.toLowerCase()]
      if (!item || !(item.right > 0)) return null
      return {
        eo: eo.normalize("NFC"),
        de,
        stufe: alsStufe(item.right - item.wrong),
        zuletzt: item.last || 0,
      }
    })
    .filter(Boolean)

export const empfange = (antwort) => {
  let liste
  try {
    liste = JSON.parse(antwort)
  } catch {
    return
  }
  if (!Array.isArray(liste)) return
  alivoWoerter.update((state) => mischeWoerter(state, liste))
}

// Beim Oeffnen und beim Verlassen der App austauschen
export const starteAustausch = (bridge) => {
  const tausche = () => {
    try {
      bridge.exchangeWords(JSON.stringify(eigeneWoerter()))
    } catch {
      // ohne Alivo geht alles normal weiter
    }
  }
  window.addEventListener("verdastelo-alivo", (event) => empfange(event.detail))
  document.addEventListener("visibilitychange", tausche)
  tausche()
}
