<script lang="ts">
  // Aufgabe aus dem Wechselgespraech: Was sagt die Person als Naechstes?
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import shuffle from "lodash.shuffle"
  import Options from "./Options.svelte"
  import ChallengePanel from "./ChallengePanel.svelte"
  import DialogueBubble from "./DialogueBubble.svelte"
  import { speak, AFTER_CHECK } from "../media/sound"

  export let challenge
  export let registerResult
  export let resolveChallenge
  export let skipChallenge
  export let skipAllChallenges

  let selectedOption = null
  let submitted = false
  let options = []
  let currentId = null

  // Keine Tonspur an den Antworten, sonst verraet das Vorlesen die richtige
  const setup = () => {
    options = shuffle(challenge.options).map(({ text, correct }) => ({
      formInTargetLanguage: text,
      correct,
      audio: null,
    }))
    selectedOption = null
    submitted = false
  }

  $: if (challenge && challenge.id !== currentId) {
    currentId = challenge.id
    setup()
  }

  const sideOf = (line) => (line.who === challenge.who ? challenge.side : challenge.side === "left" ? "right" : "left")

  const submitChallenge = () => {
    if (selectedOption === null || submitted || !options[selectedOption]) return
    registerResult(options[selectedOption].correct)
    submitted = true
    speak(challenge.audio, AFTER_CHECK)
  }

  const finishChallenge = () => {
    if (!submitted) return
    setup()
    resolveChallenge()
  }

  onMount(() => {
    // Die letzte Zeile vor der Luecke einmal vorlesen
    const last = challenge.context[challenge.context.length - 1]
    if (last) speak(last.audio, 300)
    hotkeys.unbind("enter")
    hotkeys("enter", () => {
      if (submitted) finishChallenge()
      else submitChallenge()
    })
  })
</script>

<div class="dialogue-task">
  <p class="kicker">💬 Gespräch · {challenge.title}</p>
  <h2 class="question">Was sagt {challenge.who}?</h2>

  <div class="chat">
    {#each challenge.context as line}
      <DialogueBubble {line} side={sideOf(line)} />
    {/each}
    {#if submitted}
      <DialogueBubble
        line={{ who: challenge.who, text: challenge.answer, de: challenge.meaning, audio: challenge.audio, phrase: [{ word: challenge.answer }] }}
        side={challenge.side}
        showGerman
      />
    {:else}
      <DialogueBubble who={challenge.who} side={challenge.side} placeholder />
    {/if}
  </div>
</div>

<form on:submit|preventDefault={submitChallenge}>
  <Options {options} bind:selectedOption disabled={submitted} />

  {#if !submitted && selectedOption !== null}
    <ChallengePanel
      message=""
      buttonText="Prüfen"
      submit
      skipAction={skipChallenge}
      skipAllAction={skipAllChallenges}
    />
  {/if}
  {#if !submitted && selectedOption === null}
    <ChallengePanel message="" buttonText="" skipAction={skipChallenge} skipAllAction={skipAllChallenges} />
  {/if}
  {#if submitted}
    {#if options[selectedOption].correct}
      <ChallengePanel
        message="Richtig! 🎉"
        messageDetail={challenge.meaning}
        buttonText="Weiter"
        correct
        buttonAction={finishChallenge}
      />
    {:else}
      <ChallengePanel
        message="Leider falsch"
        messageDetail={`Richtige Antwort: ${challenge.answer}`}
        buttonText="Weiter"
        incorrect
        buttonAction={finishChallenge}
      />
    {/if}
  {/if}
</form>

<style>
  .dialogue-task {
    max-width: 640px;
    margin: 0 auto;
  }
  .kicker {
    margin: 0;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--vs-text-muted);
  }
  .question {
    margin: 2px 0 6px;
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--vs-text);
  }
  .chat {
    padding: 4px 0;
  }
  form :global(.options) {
    padding-top: 0.6em;
  }
</style>
