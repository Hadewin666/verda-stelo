// Lernstatistik: richtige und falsche Antworten je Wort/Satz
import { get, writable } from "svelte/store"
import { loadJSON, saveJSON } from "./utils/storage"
import { dayKey } from "./daily"

const STORAGE_KEY = "verdastelo-statistik"
const DEFAULT = { items: {}, days: {}, answers: 0, right: 0 }

const join = (phrase) => (phrase || []).map(({ word }) => word).join(" ")

// Esperanto-Text und deutsche Bedeutung einer Aufgabe
export const describe = (challenge) => {
  switch (challenge.type) {
    case "cards":
    case "options":
      return { eo: challenge.formInTargetLanguage, de: challenge.meaningInSourceLanguage }
    case "shortInput":
      return { eo: challenge.formInTargetLanguage[0], de: join(challenge.phrase) }
    case "listeningExercise":
      return { eo: challenge.answer, de: challenge.meaning }
    case "chips":
      return challenge.translatesToSourceLanguage
        ? { eo: join(challenge.phrase), de: challenge.formattedSolution }
        : { eo: challenge.formattedSolution, de: join(challenge.phrase) }
    case "dialogue":
      return { eo: challenge.answer, de: challenge.meaning }
    default:
      return null
  }
}

const load = () => {
  const state = loadJSON(STORAGE_KEY, DEFAULT)
  return { ...DEFAULT, ...state }
}

export const learnStats = writable(load())
learnStats.subscribe((state) => saveJSON(STORAGE_KEY, state))

export const recordAnswer = (challenge, correct) => {
  const item = describe(challenge)
  if (!item || !item.eo) return
  const key = item.eo.toLowerCase()
  const today = dayKey()
  learnStats.update((state) => {
    const old = state.items[key] || { eo: item.eo, de: item.de, right: 0, wrong: 0 }
    const day = state.days[today] || { answers: 0, right: 0 }
    return {
      ...state,
      answers: state.answers + 1,
      right: state.right + (correct ? 1 : 0),
      days: {
        ...state.days,
        [today]: { answers: day.answers + 1, right: day.right + (correct ? 1 : 0) },
      },
      items: {
        ...state.items,
        [key]: {
          ...old,
          de: old.de || item.de,
          right: old.right + (correct ? 1 : 0),
          wrong: old.wrong + (correct ? 0 : 1),
          last: Date.now(),
        },
      },
    }
  })
}

// Die Woerter und Saetze, bei denen am haeufigsten etwas schiefging
export const hardestItems = (state = get(learnStats), count = 5) =>
  Object.values(state.items)
    .filter((item) => item.wrong > 0)
    .sort(
      (a, b) =>
        b.wrong / (b.right + b.wrong) - a.wrong / (a.right + a.wrong) ||
        b.wrong - a.wrong
    )
    .slice(0, count)
