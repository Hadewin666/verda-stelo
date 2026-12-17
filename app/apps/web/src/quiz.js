// Lektions-Quiz: Fragen ohne Hilfen, Ergebnis in Sternen
import shuffle from "lodash.shuffle"
import { writable } from "svelte/store"
import { loadJSON, saveJSON } from "./utils/storage"
import { arrangeWithSpacing } from "./lessonPlan"

const STORAGE_KEY = "verdastelo-sterne"
export const QUIZ_SIZE = 10

// Fehler (falsch oder uebersprungen) -> Sterne. Ab 5 Fehlern nicht bestanden.
export const starsFor = (mistakes) =>
  mistakes === 0 ? 3 : mistakes <= 2 ? 2 : mistakes <= 4 ? 1 : 0

export const STAR_RULES = "Fehlerfrei: 3 Sterne · 1–2 Fehler: 2 · 3–4 Fehler: 1"

export const quizStars = writable(loadJSON(STORAGE_KEY, {}))
quizStars.subscribe((state) => saveJSON(STORAGE_KEY, state))

export const saveQuizResult = (skillId, stars) => {
  let improved = false
  quizStars.update((state) => {
    const old = state[skillId] || { best: 0, tries: 0 }
    improved = stars > old.best
    return {
      ...state,
      [skillId]: {
        best: Math.max(old.best, stars),
        last: stars,
        tries: (old.tries || 0) + 1,
        at: Date.now(),
      },
    }
  })
  return improved
}

export const totalStars = (state) =>
  Object.values(state).reduce((sum, entry) => sum + (entry.best || 0), 0)

// Quizfragen: hoechstens eine Aufgabe je Wort/Satz, keine Bildkarten
// (zu leicht), hoechstens zwei Gespraechsaufgaben, gemischte Aufgabentypen
const QUIZ_TYPES = ["shortInput", "chips", "listeningExercise", "options", "dialogue"]

export const planQuiz = (challenges, { size = QUIZ_SIZE, sound = true } = {}) => {
  const allowed = challenges.filter(
    ({ type }) =>
      QUIZ_TYPES.includes(type) && (sound || type !== "listeningExercise")
  )
  const groups = new Map()
  allowed.forEach((challenge) => {
    if (!groups.has(challenge.group)) groups.set(challenge.group, [])
    groups.get(challenge.group).push(challenge)
  })
  const picks = shuffle([...groups.values()]).map((list) => shuffle(list)[0])
  const dialogues = picks.filter(({ type }) => type === "dialogue").slice(0, 2)
  const others = picks.filter(({ type }) => type !== "dialogue")

  // Typen abwechseln: reihum aus jedem Typ eine Aufgabe nehmen
  const byType = new Map()
  others.forEach((challenge) => {
    if (!byType.has(challenge.type)) byType.set(challenge.type, [])
    byType.get(challenge.type).push(challenge)
  })
  const chosen = [...dialogues]
  const queues = shuffle([...byType.values()])
  while (chosen.length < size && queues.some((queue) => queue.length)) {
    queues.forEach((queue) => {
      if (chosen.length < size && queue.length) chosen.push(queue.shift())
    })
  }
  const queuesById = new Map(chosen.map((challenge) => [challenge.group, [challenge]]))
  return arrangeWithSpacing(queuesById, { gap: 1, reviewFrom: 0 })
}
