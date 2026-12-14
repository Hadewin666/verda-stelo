import { Howl, Howler } from "howler"
import { get } from "svelte/store"
import { prefs } from "../prefs"

const disableHowlerForCypress = () => {
  if (
    Howler.volume() !== 0 &&
    typeof window !== "undefined" &&
    window.Cypress
  ) {
    Howler.volume(0)
    console.log("Sounds while testing with cypress are disabled")
  }
}

// Ton aus in den Einstellungen: alles stumm, auch bereits laufende Wiedergabe
prefs.subscribe((state) => {
  if (typeof window === "undefined") return
  Howler.mute(!state.sound)
})

const soundEnabled = () => get(prefs).sound

const effect = (name) => {
  const howl = new Howl({
    src: [`sound/${name}.mp3`],
    onload: disableHowlerForCypress,
  })
  return {
    play: () => {
      if (soundEnabled()) howl.play()
    },
  }
}

const sound = {
  correct: effect("correct"),
  wrong: effect("wrong"),
  fanfare: effect("fanfare"),
}

let currentVoice = null
let pendingVoice = null

export const stopVoice = () => {
  clearTimeout(pendingVoice)
  pendingVoice = null
  if (currentVoice) {
    currentVoice.unload()
    currentVoice = null
  }
}

// Spielt eine Sprachdatei; eine neue unterbricht die vorige.
// delay: kurz warten, z. B. bis der Richtig/Falsch-Ton vorbei ist
export const playAudio = (type, filename, delay = 0) => {
  if (!filename || !soundEnabled()) return
  stopVoice()
  const start = () => {
    pendingVoice = null
    disableHowlerForCypress()
    currentVoice = new Howl({ src: [`${type}/${filename}.mp3`] })
    currentVoice.play()
  }
  if (delay) {
    pendingVoice = setTimeout(start, delay)
  } else {
    start()
  }
}

export const speak = (audioId, delay = 0) => playAudio("voice", audioId, delay)

// Nach dem Pruefen: Loesung vorlesen, wenn der Richtig/Falsch-Ton vorbei ist
export const AFTER_CHECK = 550

export default sound
