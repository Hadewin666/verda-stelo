<script lang="ts">
  // Galgenmaennchen: Esperanto-Wort Buchstabe fuer Buchstabe erraten
  import { createEventDispatcher, onMount } from "svelte"
  import Hint from "./Hint.svelte"
  import GameResult from "./GameResult.svelte"
  import { LETTERS, saveRecord, sample } from "../../games"
  import { speak } from "../../media/sound"
  import sound from "../../media/sound"

  export let words = []
  const dispatch = createEventDispatcher()
  const MAX = 7

  const candidates = () => {
    const good = words.filter((w) => w.eo.replace(/[^a-zĉĝĥĵŝŭ]/gi, "").length >= 4)
    return good.length >= 3 ? good : words
  }

  let word = null
  let letters = []
  let guessed = new Set()
  let wrong = 0
  let streak = 0
  let state = "playing" // playing | won | lost | over
  let isRecord = false

  const next = () => {
    const pool = candidates().filter((w) => !word || w.eo !== word.eo)
    word = sample(pool.length ? pool : candidates(), 1)[0]
    letters = [...word.eo.toLowerCase()]
    guessed = new Set()
    wrong = 0
    state = "playing"
  }

  const isLetter = (c) => LETTERS.includes(c)
  // Mehrere Woerter (z. B. "bonan tagon") nur zwischen den Woertern umbrechen
  $: parts = word ? word.eo.toLowerCase().split(/\s+/) : []
  $: solved = word && letters.every((c) => !isLetter(c) || guessed.has(c))

  const guess = (letter) => {
    if (state !== "playing" || guessed.has(letter)) return
    guessed = new Set([...guessed, letter])
    if (!letters.includes(letter)) {
      wrong += 1
      if (wrong >= MAX) {
        state = "lost"
        sound.wrong.play()
        speak(word.audio, 400)
      }
    } else if (letters.every((c) => !isLetter(c) || guessed.has(c))) {
      state = "won"
      streak += 1
      sound.correct.play()
      speak(word.audio, 400)
    }
  }

  const finishRound = () => {
    if (state === "won") return next()
    // verloren: Serie zu Ende
    isRecord = saveRecord("galgen", streak, true)
    state = "over"
  }

  const restart = () => {
    streak = 0
    isRecord = false
    next()
  }

  onMount(() => {
    next()
    const onKey = (event) => {
      const key = (event.key || "").toLowerCase()
      if (isLetter(key)) guess(key)
      if (key === "enter" && (state === "won" || state === "lost")) finishRound()
    }
    window.addEventListener("keydown", onKey)
    return () => window.removeEventListener("keydown", onKey)
  })
</script>

{#if state === "over"}
  <GameResult
    pose={streak > 0 ? "stolz" : "traurig"}
    title={streak > 0 ? `${streak} ${streak === 1 ? "Wort" : "Wörter"} am Stück!` : "Schade!"}
    text={`Das Wort war „${word.eo}“.`}
    {isRecord}
    on:again={restart}
    on:exit={() => dispatch("exit")}
  />
{:else if word}
  <div class="game" data-test="hangman">
    <p class="streak">Serie: {streak}</p>
    <Hint {word} />
    <svg viewBox="0 0 120 110" class="gallows" aria-label={`${wrong} von ${MAX} Fehlern`}>
      <g class="frame">
        <line x1="10" y1="104" x2="70" y2="104" />
        <line x1="25" y1="104" x2="25" y2="8" />
        <line x1="25" y1="8" x2="80" y2="8" />
        <line x1="25" y1="26" x2="43" y2="8" />
        <line x1="80" y1="8" x2="80" y2="20" />
      </g>
      <g class="man">
        {#if wrong >= 1}<circle cx="80" cy="30" r="10" />{/if}
        {#if wrong >= 2}<line x1="80" y1="40" x2="80" y2="70" />{/if}
        {#if wrong >= 3}<line x1="80" y1="48" x2="66" y2="60" />{/if}
        {#if wrong >= 4}<line x1="80" y1="48" x2="94" y2="60" />{/if}
        {#if wrong >= 5}<line x1="80" y1="70" x2="68" y2="90" />{/if}
        {#if wrong >= 6}<line x1="80" y1="70" x2="92" y2="90" />{/if}
        {#if wrong >= 7}<path d="M75 27 l4 4 m0 -4 l-4 4 M81 27 l4 4 m0 -4 l-4 4" />{/if}
      </g>
    </svg>
    <div class="word" data-test="hangman word">
      {#each parts as part}
        <span class="part">
          {#each [...part] as c}
            {#if !isLetter(c)}
              <span class="gap">{c}</span>
            {:else}
              <span class="slot" class:missed={state === "lost" && !guessed.has(c)}
                >{guessed.has(c) || state !== "playing" ? c : ""}</span
              >
            {/if}
          {/each}
        </span>
      {/each}
    </div>
    {#if state === "playing"}
      <div class="keys">
        {#each LETTERS as letter}
          <button
            type="button"
            class="key"
            class:hit={guessed.has(letter) && letters.includes(letter)}
            class:miss={guessed.has(letter) && !letters.includes(letter)}
            disabled={guessed.has(letter)}
            data-letter={letter}
            on:click={() => guess(letter)}>{letter}</button
          >
        {/each}
      </div>
    {:else}
      <div class="round-end">
        <p class="msg">{state === "won" ? "Bonege! Richtig." : `Das Wort war „${word.eo}“.`}</p>
        <button type="button" class="primary" on:click={finishRound}
          >{state === "won" ? "Nächstes Wort" : "Weiter"}</button
        >
      </div>
    {/if}
  </div>
{/if}

<style>
  .game {
    text-align: center;
  }
  .streak {
    margin: 0;
    font-size: 0.85rem;
    color: var(--vs-text-muted);
    font-weight: 700;
  }
  .gallows {
    width: 150px;
    height: 138px;
  }
  .frame line {
    stroke: var(--vs-text-muted);
    stroke-width: 4;
    stroke-linecap: round;
  }
  .man circle,
  .man line,
  .man path {
    stroke: var(--vs-danger);
    stroke-width: 4;
    stroke-linecap: round;
    fill: none;
  }
  .man path {
    stroke-width: 2;
  }
  .word {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 6px 22px;
    margin: 10px 0 16px;
  }
  .part {
    display: inline-flex;
    gap: 6px;
  }
  .slot {
    width: 1.6em;
    height: 1.9em;
    border-bottom: 3px solid var(--vs-text);
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--vs-text);
    line-height: 1.8em;
  }
  .slot.missed {
    color: var(--vs-danger);
  }
  .gap {
    font-size: 1.5rem;
    font-weight: 800;
    line-height: 1.8em;
    color: var(--vs-text);
  }
  .keys {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 6px;
    max-width: 420px;
    margin: 0 auto;
  }
  .key {
    font: inherit;
    font-size: 1.15rem;
    font-weight: 700;
    padding: 8px 0;
    border-radius: 10px;
    border: 2px solid var(--vs-border);
    border-bottom-width: 4px;
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
    touch-action: manipulation;
  }
  .key:disabled {
    cursor: default;
  }
  .key.hit {
    background: var(--vs-success-soft);
    border-color: var(--vs-success);
    color: var(--vs-success);
  }
  .key.miss {
    background: var(--vs-surface-3);
    border-color: var(--vs-surface-3);
    color: var(--vs-text-muted);
  }
  .round-end .msg {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--vs-text);
  }
  .primary {
    font: inherit;
    font-weight: 700;
    padding: 10px 22px;
    border-radius: 12px;
    border: none;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    cursor: pointer;
  }
</style>
