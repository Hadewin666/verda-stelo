<script lang="ts">
  // 60-Sekunden-Rennen: so viele Woerter wie moeglich uebersetzen
  import { createEventDispatcher, onDestroy, onMount } from "svelte"
  import shuffle from "lodash.shuffle"
  import GameResult from "./GameResult.svelte"
  import { saveRecord, sample } from "../../games"
  import sound, { speak } from "../../media/sound"

  export let words = []
  const dispatch = createEventDispatcher()
  const SECONDS = 60

  let left = SECONDS
  let score = 0
  let wrongCount = 0
  let word = null
  let options = []
  let feedback = null // index der gewaehlten Antwort
  let state = "ready" // ready | playing | over
  let timer = null
  let isRecord = false
  let lastEo = null

  const nextWord = () => {
    const pool = words.filter((w) => w.eo !== lastEo)
    word = sample(pool.length ? pool : words, 1)[0]
    lastEo = word.eo
    const others = shuffle(words.filter((w) => w.de.toLowerCase() !== word.de.toLowerCase()))
    const seen = new Set([word.de.toLowerCase()])
    const wrong = []
    for (const w of others) {
      if (wrong.length >= 3) break
      if (seen.has(w.de.toLowerCase())) continue
      seen.add(w.de.toLowerCase())
      wrong.push(w)
    }
    options = shuffle([{ de: word.de, correct: true }, ...wrong.map((w) => ({ de: w.de, correct: false }))])
    feedback = null
  }

  const start = () => {
    left = SECONDS
    score = 0
    wrongCount = 0
    isRecord = false
    state = "playing"
    nextWord()
    clearInterval(timer)
    timer = setInterval(() => {
      left -= 1
      if (left <= 0) end()
    }, 1000)
  }

  const end = () => {
    clearInterval(timer)
    left = 0
    isRecord = saveRecord("rennen", score, true)
    state = "over"
  }

  const choose = (index) => {
    if (state !== "playing" || feedback !== null) return
    feedback = index
    if (options[index].correct) {
      score += 1
      sound.correct.play()
      setTimeout(() => state === "playing" && nextWord(), 250)
    } else {
      wrongCount += 1
      sound.wrong.play()
      setTimeout(() => state === "playing" && nextWord(), 900)
    }
  }

  onMount(() => {
    const onKey = (event) => {
      const n = parseInt(event.key, 10)
      if (n >= 1 && n <= options.length) choose(n - 1)
    }
    window.addEventListener("keydown", onKey)
    return () => window.removeEventListener("keydown", onKey)
  })
  onDestroy(() => clearInterval(timer))
</script>

{#if state === "over"}
  <GameResult
    pose={score >= 15 ? "jubeln" : score >= 8 ? "daumen" : "denken"}
    title={`${score} Punkte`}
    text={`${wrongCount} ${wrongCount === 1 ? "Fehler" : "Fehler"} in 60 Sekunden`}
    {isRecord}
    on:again={start}
    on:exit={() => dispatch("exit")}
  />
{:else if state === "ready"}
  <div class="game ready">
    <p>Was bedeutet das Esperanto-Wort? Tippe so schnell wie möglich die richtige Übersetzung an.</p>
    <button type="button" class="primary" data-test="race start" on:click={start}>Los geht's!</button>
  </div>
{:else if word}
  <div class="game" data-test="race">
    <div class="top">
      <span class="time" class:low={left <= 10}>⏱ {left}</span>
      <span class="points">{score} Punkte</span>
    </div>
    <div class="timebar"><div style={`width: ${(left / SECONDS) * 100}%`} /></div>
    <button type="button" class="word" on:click={() => speak(word.audio)} data-test="race word">{word.eo}</button>
    <div class="options">
      {#each options as option, i}
        <button
          type="button"
          class="option"
          class:right={feedback !== null && option.correct}
          class:wrong={feedback === i && !option.correct}
          on:click={() => choose(i)}>{option.de}</button
        >
      {/each}
    </div>
  </div>
{/if}

<style>
  .game {
    text-align: center;
  }
  .ready p {
    font-size: 1.05rem;
    color: var(--vs-text);
    max-width: 420px;
    margin: 10px auto 18px;
  }
  .top {
    display: flex;
    justify-content: space-between;
    font-weight: 800;
    font-size: 1.1rem;
    max-width: 460px;
    margin: 0 auto;
    color: var(--vs-text);
  }
  .time.low {
    color: var(--vs-danger);
  }
  .timebar {
    height: 8px;
    border-radius: 4px;
    background: var(--vs-surface-3);
    max-width: 460px;
    margin: 6px auto 18px;
    overflow: hidden;
  }
  .timebar div {
    height: 100%;
    background: var(--vs-accent);
    transition: width 1s linear;
  }
  .word {
    font: inherit;
    font-size: 2.2rem;
    font-weight: 800;
    color: var(--vs-primary);
    background: none;
    border: none;
    cursor: pointer;
    margin-bottom: 14px;
  }
  .options {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    max-width: 460px;
    margin: 0 auto;
  }
  .option {
    font: inherit;
    font-size: 1.05rem;
    font-weight: 700;
    min-height: 3.4rem;
    padding: 8px;
    border-radius: 12px;
    border: 2px solid var(--vs-border);
    border-bottom-width: 4px;
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
    touch-action: manipulation;
  }
  .option.right {
    border-color: var(--vs-success);
    background: var(--vs-success-soft);
  }
  .option.wrong {
    border-color: var(--vs-danger);
    background: var(--vs-danger-soft);
    animation: shake 0.3s;
  }
  @keyframes shake {
    25% {
      transform: translateX(-5px);
    }
    75% {
      transform: translateX(5px);
    }
  }
  .primary {
    font: inherit;
    font-weight: 700;
    padding: 12px 26px;
    border-radius: 12px;
    border: none;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    cursor: pointer;
    font-size: 1.1rem;
  }
</style>
