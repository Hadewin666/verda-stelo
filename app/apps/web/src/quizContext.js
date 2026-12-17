// Im Lektions-Quiz gibt es keine Hilfen (keine Uebersetzung beim Antippen,
// kein Vorlesen der Auswahl). Komponenten fragen das ueber den Kontext ab.
import { getContext, setContext } from "svelte"

const KEY = "verdastelo-quiz"

export const setQuizMode = (value) => setContext(KEY, Boolean(value))
export const isQuizMode = () => Boolean(getContext(KEY))
