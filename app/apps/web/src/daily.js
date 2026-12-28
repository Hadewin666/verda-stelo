// Tagesziel und Serie (Streak), gespeichert im Browser (localStorage)
import { get, writable } from "svelte/store"
import isBrowser from "./utils/isBrowser"

const STORAGE_KEY = "esperanto-tagesziel"
export const GOAL_OPTIONS = [1, 2, 3, 5]
const DEFAULT_STATE = { goal: 2, days: {} }

export const dayKey = (date = new Date()) => {
  const y = date.getFullYear()
  const m = String(date.getMonth() + 1).padStart(2, "0")
  const d = String(date.getDate()).padStart(2, "0")
  return `${y}-${m}-${d}`
}

const shiftDays = (date, delta) => {
  const copy = new Date(date.getTime())
  copy.setDate(copy.getDate() + delta)
  return copy
}

const load = () => {
  if (!isBrowser()) return { ...DEFAULT_STATE }
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY)
    if (!raw) return { ...DEFAULT_STATE }
    const parsed = JSON.parse(raw)
    return {
      goal: GOAL_OPTIONS.includes(parsed.goal) ? parsed.goal : DEFAULT_STATE.goal,
      days: parsed.days && typeof parsed.days === "object" ? parsed.days : {},
    }
  } catch {
    return { ...DEFAULT_STATE }
  }
}

const save = (state) => {
  if (!isBrowser()) return
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
  } catch {
    // z. B. privater Modus: dann eben ohne Speichern
  }
}

export const daily = writable(load())

daily.subscribe(save)

// Ein Tag zaehlt fuer die Serie, wenn das Tagesziel erreicht wurde.
// Ist heute noch nicht geschafft, laeuft die Serie bis gestern weiter.
export const getStreak = (state, today = new Date()) => {
  const reached = (date) => (state.days[dayKey(date)] || 0) >= state.goal
  let streak = 0
  let cursor = reached(today) ? today : shiftDays(today, -1)
  while (reached(cursor)) {
    streak += 1
    cursor = shiftDays(cursor, -1)
  }
  return streak
}

export const getToday = (state) => state.days[dayKey()] || 0

export const getBestStreak = (state) => {
  const keys = Object.keys(state.days)
    .filter((key) => state.days[key] >= state.goal)
    .sort()
  let best = 0
  let current = 0
  let previous = null
  keys.forEach((key) => {
    const date = new Date(`${key}T12:00:00`)
    if (previous && dayKey(shiftDays(previous, 1)) === key) {
      current += 1
    } else {
      current = 1
    }
    best = Math.max(best, current)
    previous = date
  })
  return best
}

// Letzte 7 Tage fuer die Wochenansicht
export const getWeek = (state, today = new Date()) => {
  const names = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"]
  const result = []
  for (let i = 6; i >= 0; i -= 1) {
    const date = shiftDays(today, -i)
    const count = state.days[dayKey(date)] || 0
    result.push({
      label: names[date.getDay()],
      count,
      reached: count >= state.goal,
      isToday: i === 0,
    })
  }
  return result
}

const notifyServer = () => {
  // Optional: meldet dem Pi, dass heute geuebt wurde (z. B. fuer Home Assistant).
  // Ohne Konfiguration antwortet der Server einfach mit 204.
  if (!isBrowser() || typeof fetch === "undefined") return
  // Auf GitHub Pages (Unterordner) gibt es keinen Server, der zuhoert
  if (new URL(document.baseURI).pathname !== "/") return
  try {
    const state = get(daily)
    const params = `tag=${dayKey()}&heute=${getToday(state)}&ziel=${state.goal}`
    fetch(`api/geuebt?${params}`, {
      method: "POST",
      keepalive: true,
    }).catch(() => {})
  } catch {
    // egal
  }
}

export const recordLesson = () => {
  daily.update((state) => {
    const key = dayKey()
    return {
      ...state,
      days: { ...state.days, [key]: (state.days[key] || 0) + 1 },
    }
  })
  notifyServer()
}

export const setGoal = (goal) => {
  if (!GOAL_OPTIONS.includes(goal)) return
  daily.update((state) => ({ ...state, goal }))
}
