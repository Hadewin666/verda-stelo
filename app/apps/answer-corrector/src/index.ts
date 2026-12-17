import levenshtein from "js-levenshtein"

const id = (x: string): string => x

// Satzzeichen zaehlen nie als Fehler: Apostrophe fallen weg ("geht's" = "gehts"),
// alle anderen Zeichen werden zu Leerzeichen ("Ne zorgu,ĉio" = "Ne zorgu ĉio").
// Bewusst ohne \p{P}, damit es auch mit aelteren Build-Werkzeugen laeuft.
export const ignorePunctuation = (form: string): string =>
  form
    .replace(/['’‘`´]/g, "")
    .replace(/[!¡?¿,.;:"„“”‚«»‹›()[\]{}…–—\-\/*]/g, " ")
const ignoreCasing = (form: string): string => form.toLowerCase()
const ignoreWhitespace = (form: string): string =>
  form.replace(/^\s+|\s+$/g, "").replace(/\s+/g, " ")

// Esperanto x-System: cx -> ĉ, gx -> ĝ, hx -> ĥ, jx -> ĵ, sx -> ŝ, ux -> ŭ
const X_SYSTEM: { [key: string]: string } = {
  c: "ĉ",
  g: "ĝ",
  h: "ĥ",
  j: "ĵ",
  s: "ŝ",
  u: "ŭ",
}
export const convertXSystem = (form: string): string =>
  form.replace(/([cghjsu])x/gi, (_match, letter: string) => {
    const converted = X_SYSTEM[letter.toLowerCase()]
    return letter === letter.toUpperCase() ? converted.toUpperCase() : converted
  })

export const normalize = (form: string): string =>
  ignoreWhitespace(ignoreCasing(ignorePunctuation(convertXSystem(form))))

// Eine falsche Zeitform ist kein Tippfehler: "venis" statt "venos" zaehlt als Fehler.
const VERB_ENDUNG = /^(.+?)(as|is|os|us|u|i)$/
const isWrongVerbEnding = (sentence1: string, sentence2: string): boolean => {
  const a = normalize(sentence1).split(" ")
  const b = normalize(sentence2).split(" ")
  if (a.length !== b.length) return false
  return a.some((word, i) => {
    if (word === b[i]) return false
    const m1 = word.match(VERB_ENDUNG)
    const m2 = b[i].match(VERB_ENDUNG)
    return !!m1 && !!m2 && m1[1] === m2[1] && m1[2] !== m2[2]
  })
}

const areSentencesSimilar = (sentence1: string, sentence2: string): boolean =>
  levenshtein(normalize(sentence1), normalize(sentence2)) <= 1 &&
  !isWrongVerbEnding(sentence1, sentence2)

const areSentencesIdentical = (sentence1: string, sentence2: string): boolean =>
  normalize(sentence1) === normalize(sentence2)

const getSuggestion = ({
  alwaysSuggest,
  answer,
  mappedForm,
  suggester,
  form,
}: {
  alwaysSuggest?: boolean
  answer: string
  mappedForm: string
  suggester: (form: string) => string
  form: string
}): string =>
  !alwaysSuggest && areSentencesIdentical(answer, mappedForm)
    ? ""
    : suggester(form)

const evaluateAnswerRaw = ({
  validAnswers,
  answer,
  suggester,
  alwaysSuggest,
  mapper,
}: {
  validAnswers: string[]
  answer: string
  suggester: (form: string) => string
  alwaysSuggest?: boolean
  mapper: (form: string) => string
}): { correct: boolean; suggestion: string } => {
  let correct = false,
    suggestion = ""

  validAnswers.forEach((form) => {
    const mappedForm = mapper(form)
    if (areSentencesSimilar(answer, mappedForm)) {
      if (correct && !suggestion) {
        return
      }
      correct = true
      suggestion = getSuggestion({
        alwaysSuggest,
        answer,
        mappedForm,
        suggester,
        form,
      })
    }
  })

  return { correct, suggestion }
}

export default function evaluateAnswer({
  validAnswers,
  answer,
}: {
  validAnswers: string[]
  answer: string
}): { correct: boolean; suggestion: string } {
  // Satzzeichen werden schon beim Normalisieren ignoriert. Ein Hinweis kommt
  // nur bei einem echten Tippfehler (ein Buchstabe falsch, fehlt oder zu viel).
  if (!normalize(answer)) return { correct: false, suggestion: "" }
  return evaluateAnswerRaw({
    mapper: id,
    validAnswers,
    answer,
    suggester: (form) => `Richtige Schreibweise: ${form}`,
  })
}
