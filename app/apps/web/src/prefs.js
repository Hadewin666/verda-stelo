// Einstellungen (Ton, Tastatur), gespeichert im Browser (localStorage)
import { writable } from "svelte/store"
import isBrowser from "./utils/isBrowser"

const STORAGE_KEY = "verdastelo-einstellungen"

const DEFAULTS = {
  // Soundeffekte und Sprachausgabe. Aus = auch keine Hoeraufgaben.
  sound: true,
  // Eigene Esperanto-Tastatur: Sonderzeichen-Leiste ausblenden
  esperantoKeyboard: false,
}

const load = () => {
  if (!isBrowser()) return { ...DEFAULTS }
  try {
    const parsed = JSON.parse(window.localStorage.getItem(STORAGE_KEY) || "{}")
    const result = { ...DEFAULTS }
    Object.keys(DEFAULTS).forEach((key) => {
      if (typeof parsed[key] === typeof DEFAULTS[key]) result[key] = parsed[key]
    })
    return result
  } catch {
    return { ...DEFAULTS }
  }
}

export const prefs = writable(load())

prefs.subscribe((state) => {
  if (!isBrowser()) return
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
  } catch {
    // z. B. privater Modus: dann eben ohne Speichern
  }
})

export const setPref = (key, value) =>
  prefs.update((state) => ({ ...state, [key]: value }))
