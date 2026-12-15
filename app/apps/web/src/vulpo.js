// Vulpo, das Maskottchen: Posen, Sprueche und Tipps

export const POSES = [
  "stehen", "stolz", "sitzen", "daumen", "jubeln",
  "lesen", "denken", "liegen", "stern", "traurig",
  "fliegen", "ruecken", "fahne", "zeigen", "schlafen",
]

export const pick = (list) => list[Math.floor(Math.random() * list.length)]

// Nach einer richtigen Antwort
export const PRAISE = [
  "Bonege! 🎉",
  "Perfekte!",
  "Ĝuste – super!",
  "Tre bone!",
  "Brave, weiter so!",
  "Mojose! Richtig.",
  "Bone farite!",
]
export const PRAISE_POSES = ["daumen", "jubeln", "stern"]

// Nach einer falschen Antwort
export const COMFORT = [
  "Preskaŭ! So heißt es richtig:",
  "Ne gravas – merk dir das hier:",
  "Fast! Schau mal:",
  "Kein Problem, das kommt noch:",
]
export const COMFORT_POSES = ["denken", "traurig"]

// Meldungen waehrend der Lektion
export const STREAK_MESSAGES = {
  3: "Tri sinsekve! Drei richtig in Folge 🔥",
  8: "Ok sinsekve! Du bist in Fahrt!",
}
export const HALFWAY = "Duono farita! Die Hälfte ist geschafft."
export const LAST_ONE = "Lasta tasko! Noch eine Aufgabe."

// Abschluss einer Lektion, je nach Ergebnis
export const finishFor = ({ correct = 0, incorrect = 0 }) => {
  if (correct === 0) {
    return { pose: "sitzen", text: "Diesmal übersprungen – Vulpo wartet auf dich!" }
  }
  if (incorrect === 0) return { pose: "jubeln", text: "Perfekte! Alles richtig." }
  const ratio = correct / (correct + incorrect)
  if (ratio >= 0.85) return { pose: "stern", text: "Bonege! Fast alles richtig." }
  if (ratio >= 0.6) return { pose: "fahne", text: "Bone farite! Weiter so." }
  return { pose: "liegen", text: "Puh, das war knifflig. Wiederholen hilft!" }
}

// Kleine Tipps zu Esperanto und zur App
export const TIPS = [
  "Im Esperanto liegt die Betonung immer auf der vorletzten Silbe: a-MI-ko, sa-LU-ton.",
  "Hauptwörter enden auf -o, Eigenschaftswörter auf -a: bela floro – eine schöne Blume.",
  "Die Mehrzahl bildest du mit -j: hundo → hundoj.",
  "Wen oder was? Das Objekt bekommt ein -n: Mi vidas la katon.",
  "Gegenwart endet auf -as: mi lernas, vi lernas, ŝi lernas – für alle gleich!",
  "Vergangenheit -is, Zukunft -os: mi lernis, mi lernos.",
  "Mit mal- drehst du die Bedeutung um: bona → malbona.",
  "-et- verkleinert, -eg- vergrößert: domo, dometo, domego.",
  "Ja/Nein-Fragen beginnen mit Ĉu: Ĉu vi venas?",
  "Kein ĉ auf der Tastatur? Tippe cx – die App macht ĉ daraus. Genauso gx, sx, jx, hx, ux.",
  "Umstandswörter enden auf -e: rapide – schnell.",
  "-ej- bezeichnet einen Ort: lerni → lernejo (Schule).",
  "-in- macht weiblich: patro → patrino.",
  "Es gibt nur einen Artikel: la – für alles.",
  "Esperanto spricht man, wie man es schreibt. Ĝ klingt wie „dsch“ in Dschungel.",
  "C spricht man wie das „z“ in Zeit: centro.",
  "-ul- macht eine Person: juna → junulo (ein junger Mensch).",
  "Tippe auf Wörter mit gepunkteter Linie, dann siehst du die Übersetzung.",
  "Tippe auf Bildkarten oder Wortbausteine, um sie zu hören.",
  "Unter ⚙️ kannst du den Ton ausschalten, dein Tagesziel ändern oder den Dunkelmodus wählen.",
  "Esperanto wurde 1887 von L. L. Zamenhof veröffentlicht.",
]

// Tag seit 1970 in Ortszeit (fuer "Wort des Tages")
export const dayNumber = (date = new Date()) =>
  Math.floor(
    (Date.UTC(date.getFullYear(), date.getMonth(), date.getDate()) -
      Date.UTC(1970, 0, 1)) /
      86400000
  )

export const wordOfTheDay = (words, date = new Date()) => {
  if (!words || !words.length) return null
  // mischen, aber jeden Tag gleich (damit nicht alphabetisch)
  const index = (dayNumber(date) * 7919) % words.length
  return words[index]
}
