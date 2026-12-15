// Merkt sich je Lektion, wie oft welches Wort / welcher Satz schon dran war,
// damit die naechste Runde andere Woerter bevorzugt.
import isBrowser from "./isBrowser"

const KEY = "verdastelo-gesehen"

const load = () => {
  if (!isBrowser()) return {}
  try {
    return JSON.parse(window.localStorage.getItem(KEY) || "{}") || {}
  } catch {
    return {}
  }
}

export const getSeen = (skillId) => load()[skillId] || {}

export const markSeen = (skillId, groups) => {
  if (!isBrowser() || !skillId) return
  const all = load()
  const seen = { ...(all[skillId] || {}) }
  groups.forEach((group) => {
    seen[group] = (seen[group] || 0) + 1
  })
  all[skillId] = seen
  try {
    window.localStorage.setItem(KEY, JSON.stringify(all))
  } catch {
    // ohne Speicher eben ohne Gedaechtnis
  }
}
