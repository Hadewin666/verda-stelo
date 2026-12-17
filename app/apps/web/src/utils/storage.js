// Kleine Helfer fuer localStorage (ohne Absturz im privaten Modus)
import isBrowser from "./isBrowser"

export const loadJSON = (key, fallback) => {
  if (!isBrowser()) return fallback
  try {
    const raw = window.localStorage.getItem(key)
    if (!raw) return fallback
    const parsed = JSON.parse(raw)
    return parsed && typeof parsed === "object" ? parsed : fallback
  } catch {
    return fallback
  }
}

export const saveJSON = (key, value) => {
  if (!isBrowser()) return
  try {
    window.localStorage.setItem(key, JSON.stringify(value))
  } catch {
    // egal
  }
}
