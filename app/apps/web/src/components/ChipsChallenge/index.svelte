<script lang="ts">
  // Wortbausteine: Woerter antippen, um den Satz zu bauen.
  // Reine Svelte-Logik ohne Drag-and-drop-Bibliothek, damit es auf
  // Touchscreens zuverlaessig funktioniert.
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import shuffle from "lodash.shuffle"
  import ChallengePanel from "../ChallengePanel.svelte"
  import Phrase from "../Phrase.svelte"
  import { speak, AFTER_CHECK } from "../../media/sound"
  import { isQuizMode } from "../../quizContext"
  import { istRichtigeReihenfolge } from "../../wortstellung"

  export let challenge
  export let registerResult
  export let resolveChallenge
  export let skipChallenge
  export let skipAllChallenges

  type Chip = { key: number; text: string; used: boolean }
  // Im Quiz werden die Bausteine nicht vorgelesen
  const quiz = isQuizMode()

  let submitted = false
  let correct = null
  // richtig, aber in anderer (ebenfalls richtiger) Wortstellung
  let umgestellt = false
  let pool: Chip[] = []
  let answer: number[] = []
  let currentId = null

  const setup = () => {
    pool = shuffle(challenge.chips).map((text: string, key: number) => ({
      key,
      text,
      used: false,
    }))
    answer = []
    submitted = false
    correct = null
    umgestellt = false
  }

  $: if (challenge && challenge.id !== currentId) {
    currentId = challenge.id
    setup()
  }

  const chipByKey = (key: number): Chip => pool.find((chip) => chip.key === key)

  const pick = (key: number) => {
    if (submitted) return
    const chip = chipByKey(key)
    if (!chip || chip.used) return
    chip.used = true
    pool = pool
    answer = [...answer, key]
    // Esperanto-Bausteine beim Antippen vorlesen
    if (!quiz && !challenge.translatesToSourceLanguage && challenge.chipAudio) {
      speak(challenge.chipAudio[chip.text])
    }
  }

  const unpick = (key: number) => {
    if (submitted) return
    const chip = chipByKey(key)
    if (!chip) return
    chip.used = false
    pool = pool
    answer = answer.filter((k) => k !== key)
  }

  const submitChallenge = () => {
    if (submitted || answer.length === 0) return
    // Satzzeichen zaehlen nicht; im Esperanto ist die Wortstellung recht frei
    // (Adjektiv vor/nach dem Nomen, Zeitangaben vorne/hinten ...)
    const ergebnis = istRichtigeReihenfolge({
      antwort: answer.map((key) => chipByKey(key).text),
      loesungen: challenge.solutions,
      zielDeutsch: challenge.translatesToSourceLanguage,
      formatiert: challenge.formattedSolution,
    })
    correct = ergebnis.richtig
    umgestellt = ergebnis.umgestellt
    registerResult(correct)
    submitted = true
    speak(challenge.audio, AFTER_CHECK)
  }

  const finishChallenge = () => {
    if (!submitted) return
    // Zuruecksetzen, falls dieselbe Aufgabe direkt noch einmal kommt
    setup()
    resolveChallenge()
  }

  onMount(() => {
    hotkeys.unbind("enter")
    hotkeys("enter", () => {
      if (submitted) {
        finishChallenge()
      } else {
        submitChallenge()
      }
    })
  })
</script>

<form on:submit|preventDefault={submitChallenge}>
  <div class="section">
    <p class="is-size-1 is-size-2-tablet is-size-4-mobile has-text-centered">
      Übersetze
      <Phrase phrase={challenge.phrase} />
    </p>
  </div>

  <div>
    <div id="answer" class="chips solution" data-test="answer area">
      {#each answer as key (key)}
        <button
          type="button"
          class="chip in-answer"
          data-id={chipByKey(key).text}
          disabled={submitted}
          on:click={() => unpick(key)}>{chipByKey(key).text}</button
        >
      {/each}
    </div>

    <p class="sub-instructions">
      Tippe die Wörter in der richtigen Reihenfolge an:
    </p>
    <div id="chips" class="chips pool">
      {#each pool as chip (chip.key)}
        <button
          type="button"
          class="chip"
          class:used={chip.used}
          data-id={chip.text}
          disabled={chip.used || submitted}
          aria-hidden={chip.used}
          on:click={() => pick(chip.key)}>{chip.text}</button
        >
      {/each}
    </div>
  </div>

  {#if answer.length === 0 && !submitted}
    <ChallengePanel
      message={null}
      buttonText={null}
      skipAction={skipChallenge}
      skipAllAction={skipAllChallenges}
    />
  {/if}

  {#if answer.length > 0 && !submitted}
    <ChallengePanel
      message=""
      buttonText="Prüfen"
      submit
      skipAction={skipChallenge}
      skipAllAction={skipAllChallenges}
    />
  {/if}

  {#if submitted}
    {#if !correct}
      <ChallengePanel
        message="Leider falsch"
        messageDetail={`Richtige Antwort: ${challenge.formattedSolution}`}
        buttonText="Weiter"
        incorrect
        buttonAction={finishChallenge}
      />
    {/if}
    {#if correct}
      <ChallengePanel
        message="Richtig! 🎉"
        messageDetail={umgestellt ? `Andere Wortstellung, auch richtig. Üblich: ${challenge.formattedSolution}` : null}
        buttonText="Weiter"
        correct
        buttonAction={finishChallenge}
      />
    {/if}
  {/if}
</form>

<style type="text/scss">
  @import "../../variables";

  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5em;
    align-items: flex-start;
  }

  .solution {
    min-height: 3.6em;
    padding: 0.4em 0;
    border-bottom: 2px solid var(--vs-border);
  }

  .sub-instructions {
    margin-top: 2em;
    margin-bottom: 0.6em;
  }

  .chip {
    font: inherit;
    font-size: 1.15rem;
    line-height: 1.2;
    padding: 0.45em 0.85em;
    border-radius: 10px;
    border: 2px solid var(--vs-border);
    border-bottom-width: 4px;
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
    user-select: none;
    -webkit-tap-highlight-color: transparent;
    touch-action: manipulation;
  }

  .chip:active:not(:disabled) {
    transform: translateY(2px);
    border-bottom-width: 2px;
  }

  .chip.in-answer {
    border-color: var(--vs-primary);
  }

  /* Benutzte Woerter behalten ihren Platz, damit nichts verrutscht */
  .chip.used {
    background: var(--vs-surface-3);
    border-color: var(--vs-surface-3);
    color: transparent;
    cursor: default;
  }

  .chip:disabled:not(.used) {
    cursor: default;
  }
</style>
