<script lang="ts">
  import sound from "../media/sound"
  import DeckChallenge from "./DeckChallenge/index.svelte"
  import OptionChallenge from "./OptionChallenge/index.svelte"
  import ShortInputChallenge from "./ShortInputChallenge.svelte"
  import ListeningChallenge from "./ListeningChallenge.svelte"
  import ChipsChallenge from "./ChipsChallenge/index.svelte"
  import DialogueChallenge from "./DialogueChallenge.svelte"
  import FanfareScreen from "./FanfareScreen.svelte"
  import ProgressBar from "./ProgressBar.svelte"
  import { fade, fly, scale } from "svelte/transition"
  // TODO: deal with this ignore comment
  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  import db from "../db/db"
  import isBrowser from "../utils/isBrowser"
  import { prefs } from "../prefs"
  import { planLesson } from "../lessonPlan"
  import { getSeen, markSeen } from "../utils/lessonHistory"
  import Vulpo from "./Vulpo.svelte"
  import { STREAK_MESSAGES, HALFWAY, LAST_ONE } from "../vulpo"
  import { planQuiz } from "../quiz"
  import { setQuizMode } from "../quizContext"
  import { recordAnswer } from "../learnStats"

  export let rawChallenges
  export let languageName
  export let languageCode
  export let specialCharacters
  export let reviewChallenges = []
  export let courseURL
  export let skillId
  export let expectedNumberOfChallenges
  // "lesson" oder "quiz" (ohne Hilfen, Fehler werden nicht wiederholt)
  export let mode = "lesson"

  const quiz = mode === "quiz"
  setQuizMode(quiz)

  const testChallenge =
    isBrowser() &&
    new URLSearchParams(window.location.search).get("testChallenge")

  type CardChallengeType = {
    id: string
    type: "cards"
    pictures: Array<string>
  }

  type ListeningChallengeType = {
    id: string
    type: "listeningExercise"
  }

  type OptionsChallengeType = {
    id: string
    type: "options"
  }

  type ShortInputChallengeType = {
    id: string
    type: "shortInput"
  }

  type ChipsChallengeType = {
    id: string
    type: "chips"
  }

  type ChallengeType =
    | CardChallengeType
    | ListeningChallengeType
    | OptionsChallengeType
    | ShortInputChallengeType
    | ChipsChallengeType

  const isListening = (challenge) => challenge.type === "listeningExercise"

  let review = reviewChallenges || []

  // Ton aus: Hoeraufgaben gar nicht erst einplanen
  if (!$prefs.sound) {
    rawChallenges = rawChallenges.filter((challenge) => !isListening(challenge))
    review = review.filter((challenge) => !isListening(challenge))
  }

  // Mehr verschiedene Woerter, je hoechstens zwei Aufgaben, nie direkt
  // hintereinander; dazu ein paar Wiederholungen aus frueheren Lektionen
  let challenges: Array<ChallengeType> = quiz
    ? planQuiz(rawChallenges, { sound: $prefs.sound })
    : planLesson({
        challenges: rawChallenges,
        review,
        size: expectedNumberOfChallenges,
        seen: getSeen(skillId),
      })
  const ownGroups = new Set(rawChallenges.map((challenge) => challenge.group))
  if (!quiz) {
    markSeen(
      skillId,
      [...new Set(challenges.map((challenge) => challenge.group))].filter(
        (group) => ownGroups.has(group)
      )
    )
  }
  let remainingChallenges = testChallenge
    ? [
        ...[...challenges].filter(
          (challenge) => challenge.id === testChallenge
        ),
        ...[...challenges].filter(
          (challenge) => challenge.id !== testChallenge
        ),
      ]
    : [...challenges]

  let currentChallenge = remainingChallenges.shift()
  let solvedChallenges = []

  let progress = 0
  let answered = 0
  let stats = {
    correct: 0,
    incorrect: 0,
    skipped: 0,
  }

  const preloadImage = (imageName: string) => {
    if (typeof Image === "undefined") return
    if (!/\.(jpe?g|png|svg|webp|gif)$/i.test(imageName || "")) return
    new Image().src = `images/${imageName}`
  }

  challenges &&
    challenges
      .filter(({ type }) => type === "cards")
      .map(
        ({ pictures }: CardChallengeType) =>
          pictures && pictures.map(preloadImage)
      )

  $: alternativeChallenges =
    currentChallenge &&
    rawChallenges.filter(({ id }) => id !== currentChallenge.id)

  // Vulpo meldet sich zwischendurch (Serie, Halbzeit, letzte Aufgabe)
  let toast = null
  let toastTimer = null
  let inARow = 0
  let saidHalfway = false
  let saidLast = false
  const showToast = (pose, text) => {
    clearTimeout(toastTimer)
    toast = { pose, text, key: Date.now() }
    toastTimer = setTimeout(() => (toast = null), 2600)
  }

  const registerResult = (isCorrect: boolean) => {
    // Meldung ausblenden, sobald Vulpo in der Rueckmeldung spricht
    clearTimeout(toastTimer)
    toast = null
    answered++
    recordAnswer(currentChallenge, isCorrect)
    if (isCorrect) {
      stats.correct++
      sound.correct.play()
      solvedChallenges.push(currentChallenge)
      inARow++
      if (STREAK_MESSAGES[inARow]) pendingToast = { pose: "stern", text: STREAK_MESSAGES[inARow] }
    } else {
      stats.incorrect++
      sound.wrong.play()
      // Im Quiz kommt eine falsch beantwortete Frage nicht noch einmal
      if (!quiz) remainingChallenges.push(currentChallenge)
      inARow = 0
    }
  }
  let pendingToast = null

  $: progress = quiz
    ? (answered + stats.skipped) / challenges.length
    : (solvedChallenges.length + stats.skipped) / challenges.length

  const resolveChallenge = () => {
    if (remainingChallenges) {
      currentChallenge = remainingChallenges.shift()
    }
    // Meldungen erst beim Weitergehen zeigen, nicht ueber der Rueckmeldung
    if (!currentChallenge) {
      pendingToast = null
      return
    }
    const done = (quiz ? answered : solvedChallenges.length) + stats.skipped
    if (pendingToast) {
      showToast(pendingToast.pose, pendingToast.text)
    } else if (remainingChallenges.length === 0 && !saidLast && challenges.length > 4) {
      saidLast = true
      showToast("fahne", LAST_ONE)
    } else if (!saidHalfway && done >= challenges.length / 2) {
      saidHalfway = true
      showToast("fliegen", HALFWAY)
    }
    pendingToast = null
  }

  $: skipChallenge = () => {
    stats.skipped++
    resolveChallenge()
  }

  $: skipAllChallenges = async () => {
    // Quiz abbrechen: ohne Ergebnis zurueck zur Uebersicht
    if (quiz || solvedChallenges.length == 0) {
      window.location.replace(courseURL)
      return
    }
    stats.skipped++
    remainingChallenges.forEach(() => stats.skipped++)
    remainingChallenges = []
    currentChallenge = undefined
  }

  // Ton waehrend der Lektion ausgeschaltet: offene Hoeraufgaben entfernen
  const dropListening = () => {
    // nur Hoeraufgaben, die noch kommen (nicht schon beantwortete)
    const open = (challenge) =>
      isListening(challenge) &&
      (challenge === currentChallenge || remainingChallenges.includes(challenge))
    if (!challenges.some(open)) return
    challenges = challenges.filter((challenge) => !open(challenge))
    remainingChallenges = remainingChallenges.filter(
      (challenge) => !isListening(challenge)
    )
    if (currentChallenge && isListening(currentChallenge)) {
      currentChallenge = remainingChallenges.shift()
    }
  }

  $: if (!$prefs.sound) dropListening()

  $: skipAllVoice = () => {
    // Im Quiz zaehlen weggelassene Hoeraufgaben nicht als Fehler
    if (quiz) {
      dropListening()
      return
    }
    let filteredRemainingChallenges = remainingChallenges.filter(
      (challenge) => {
        if (challenge.type === "listeningExercise") {
          stats.skipped++
          return false
        } else {
          return true
        }
      }
    )

    remainingChallenges.splice(
      0,
      remainingChallenges.length,
      ...filteredRemainingChallenges
    )
    stats.skipped++
    resolveChallenge()
  }
</script>

{#if currentChallenge}
  <div class="container" in:scale>
    <section class="section">
      <ProgressBar value={progress} />
      {#if toast}
        {#key toast.key}
          <div class="vulpo-toast" role="status" in:fly={{ x: -40, duration: 300 }} out:fade={{ duration: 300 }}>
            <Vulpo pose={toast.pose} size="2.8rem" />
            <span>{toast.text}</span>
          </div>
        {/key}
      {/if}
      {#each challenges as challenge, i (challenge.id)}
        {#if challenge.id === currentChallenge.id}
          <div
            class="challenge"
            in:fade|local={{ duration: 300, delay: 350 }}
            out:fade|local={{ duration: 300 }}
          >
            {#if quiz}
              <div class="quiz-badge">⭐ Quiz · ohne Hilfen</div>
            {:else if !ownGroups.has(challenge.group)}
              <div class="review-badge">🔁 Wiederholung</div>
            {/if}
            {#if challenge.type === "cards"}
              <DeckChallenge
                {skipChallenge}
                {currentChallenge}
                {alternativeChallenges}
                {resolveChallenge}
                {registerResult}
                {skipAllChallenges}
              />
            {/if}
            {#if challenge.type === "options"}
              <OptionChallenge
                {skipChallenge}
                {currentChallenge}
                {alternativeChallenges}
                {resolveChallenge}
                {registerResult}
                {skipAllChallenges}
              />
            {/if}
            {#if challenge.type === "shortInput"}
              <ShortInputChallenge
                {skipChallenge}
                {languageName}
                {languageCode}
                {specialCharacters}
                {registerResult}
                {resolveChallenge}
                {challenge}
                {skipAllChallenges}
              />
            {/if}
            {#if challenge.type === "listeningExercise"}
              <ListeningChallenge
                {skipChallenge}
                {languageCode}
                {specialCharacters}
                {registerResult}
                {resolveChallenge}
                {challenge}
                {skipAllChallenges}
                {skipAllVoice}
              />
            {/if}
            {#if challenge.type === "dialogue"}
              <DialogueChallenge
                {registerResult}
                {resolveChallenge}
                {challenge}
                {skipChallenge}
                {skipAllChallenges}
              />
            {/if}
            {#if challenge.type === "chips"}
              <ChipsChallenge
                {registerResult}
                {resolveChallenge}
                {challenge}
                {skipChallenge}
                {skipAllChallenges}
              />
            {/if}
          </div>
        {/if}
      {/each}
    </section>
  </div>
{/if}

{#if !currentChallenge}
  <div class="container">
    <FanfareScreen {courseURL} {skillId} {stats} {mode} total={challenges.length} />
  </div>
{/if}

<style type="text/scss">
  .section {
    padding: 1em 1.25em;
  }
  /* oben wenig Abstand, unten Platz fuer die feste Leiste */
  .challenge {
    padding: 1.25em 0 10rem;
  }
  .section {
    position: relative;
  }
  /* unten links ueber der Leiste, damit die Aufgabe frei bleibt */
  .vulpo-toast {
    position: fixed;
    z-index: 30;
    left: 12px;
    bottom: 92px;
    display: flex;
    align-items: center;
    gap: 10px;
    width: max-content;
    max-width: calc(100% - 2em);
    padding: 6px 16px 6px 8px;
    border-radius: 999px;
    background: var(--vs-surface);
    color: var(--vs-text);
    box-shadow: var(--vs-shadow), 0 0 0 2px var(--vs-primary-soft);
    font-weight: 600;
    font-size: 0.95rem;
    pointer-events: none;
  }
  .quiz-badge {
    display: inline-block;
    margin: 0 0 0.6em;
    padding: 2px 10px;
    border-radius: 99px;
    background: var(--vs-accent-soft);
    color: var(--vs-accent);
    font-size: 0.8rem;
    font-weight: 700;
  }
  .review-badge {
    display: inline-block;
    margin: 0 0 0.6em;
    padding: 2px 10px;
    border-radius: 99px;
    background: var(--vs-warning-soft);
    color: var(--vs-warning);
    font-size: 0.8rem;
    font-weight: 600;
  }
</style>
