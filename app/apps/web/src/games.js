// Minispiele: Rekorde und Wortauswahl
import { writable } from "svelte/store"
import shuffle from "lodash.shuffle"
import { loadJSON, saveJSON } from "./utils/storage"

const STORAGE_KEY = "verdastelo-spiele"

export const gameRecords = writable(loadJSON(STORAGE_KEY, {}))
gameRecords.subscribe((state) => saveJSON(STORAGE_KEY, state))

// higherIsBetter: Punkte (Rennen) oder weniger ist besser (Zuege beim Memory)
export const saveRecord = (game, value, higherIsBetter = true) => {
  let isRecord = false
  gameRecords.update((state) => {
    const old = state[game] || { best: null, played: 0 }
    isRecord =
      old.best === null ||
      (higherIsBetter ? value > old.best : value < old.best)
    return {
      ...state,
      [game]: { best: isRecord ? value : old.best, played: (old.played || 0) + 1 },
    }
  })
  return isRecord
}

export const LETTERS = "a b c ĉ d e f g ĝ h ĥ i j ĵ k l m n o p r s ŝ t u ŭ v z".split(" ")

// Woerter aus begonnenen Lektionen; bei zu wenigen die ersten Lektionen dazu
export const pickWords = (lessons, startedIds, minimum = 8) => {
  const all = lessons.flatMap((lesson) =>
    lesson.words.map((word) => ({ ...word, lesson: lesson.title, lessonId: lesson.id }))
  )
  const learned = all.filter((word) => startedIds.has(word.lessonId))
  if (learned.length >= minimum) return { words: learned, fallback: false }
  const extra = all.filter((word) => !startedIds.has(word.lessonId))
  return { words: [...learned, ...extra].slice(0, Math.max(minimum, learned.length)), fallback: true }
}

export const sample = (list, count) => shuffle(list).slice(0, count)
