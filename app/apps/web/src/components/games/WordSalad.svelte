<script lang="ts">
  // Wortsalat: Buchstaben in die richtige Reihenfolge bringen
  import { createEventDispatcher, onMount } from "svelte"
  import shuffle from "lodash.shuffle"
  import Hint from "./Hint.svelte"
  import GameResult from "./GameResult.svelte"
  import { saveRecord, sample } from "../../games"
  import sound, { speak } from "../../media/sound"

  export let words = []
  const dispatch = createEventDispatcher()
  const ROUNDS = 6

  let round = 0
  let score = 0
  let list = []
  let word = null
  let target = ""
  let pool = []
  let answer = []
  let state = "playing" // playing | right | wrong | over
  let isRecord = false

  const usable = () => {
    const good = words.filter((w) => !/\s/.test(w.eo) && w.eo.length >= 3 && w.eo.length <= 11)
    return good.length >= 3 ? good : words
  }

  const setupRound = () => {
    word = list[round]
    target = word.eo.toLowerCase()
    let letters = [...target]
    let mixed = shuffle(letters)
    for (let i = 0; i < 6 && mixed.join("") === target && new Set(letters).size > 1; i += 1) {
      mixed = shuffle(letters)
    }
    pool = mixed.map((c, key) => ({ key, c, used: false }))
    answer = []
    state = "playing"
  }

  const start = () => {
    list = sample(usable(), ROUNDS)
    while (list.length < ROUNDS && usable().length) list = [...list, ...sample(usable(), ROUNDS - list.length)]
    round = 0
    score = 0
    isRecord = false
    setupRound()
  }

  const pick = (item) => {
    if (state !== "playing" || item.used) return
    item.used = true
    pool = pool
    answer = [...answer, item]
    if (answer.length === pool.length) check()
  }

  const unpick = (item) => {
    if (state !== "playing") return
    item.used = false
    pool = pool
    answer = answer.filter((a) => a !== item)
  }

  const check = () => {
    const built = answer.map((a) => a.c).join("")
    if (built === target) {
      state = "right"
      score += 1
      sound.correct.play()
    } else {
      state = "wrong"
      sound.wrong.play()
    }
    speak(word.audio, 450)
  }

  const nextRound = () => {
    round += 1
    if (round >= list.length) {
      isRecord = saveRecord("wortsalat", score, true)
      state = "over"
      return
    }
    setupRound()
  }

  onMount(start)
</script>

{#if state === "over"}
  <GameResult
    pose={score >= ROUNDS - 1 ? "jubeln" : score >= ROUNDS / 2 ? "daumen" : "denken"}
    title={`${score} von ${list.length} richtig`}
    {isRecord}
    on:again={start}
    on:exit={() => dispatch("exit")}
  />
{:else if word}
  <div class="game" data-test="word salad">
    <p class="progress">Wort {round + 1} von {list.length} · {score} Punkte</p>
    <Hint {word} />
    <div class="answer" class:right={state === "right"} class:wrong={state === "wrong"}>
      {#each answer as item (item.key)}
        <button type="button" class="tile in" on:click={() => unpick(item)}>{item.c === " " ? "␣" : item.c}</button>
      {/each}
      {#if answer.length === 0}<span class="placeholder">Tippe die Buchstaben an</span>{/if}
    </div>
    {#if state === "playing"}
      <div class="pool">
        {#each pool as item (item.key)}
          <button type="button" class="tile" class:used={item.used} disabled={item.used} on:click={() => pick(item)}
            >{item.c}</button
          >
        {/each}
      </div>
    {:else}
      <div class="round-end">
        <p class="msg">{state === "right" ? "Bonege! 🎉" : `Richtig ist: ${word.eo}`}</p>
        <button type="button" class="primary" on:click={nextRound}>Weiter</button>
      </div>
    {/if}
  </div>
{/if}

<style>
  .game {
    text-align: center;
  }
  .progress {
    margin: 0;
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--vs-text-muted);
  }
  .answer {
    min-height: 3.6rem;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 6px;
    padding: 8px;
    margin: 0 auto 14px;
    max-width: 460px;
    border-bottom: 3px solid var(--vs-border);
  }
  .answer.right {
    border-color: var(--vs-success);
  }
  .answer.wrong {
    border-color: var(--vs-danger);
  }
  .placeholder {
    color: var(--vs-text-muted);
    font-size: 0.9rem;
  }
  .pool {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 8px;
    max-width: 460px;
    margin: 0 auto;
  }
  .tile {
    font: inherit;
    width: 2.6rem;
    height: 2.9rem;
    font-size: 1.4rem;
    font-weight: 800;
    border-radius: 10px;
    border: 2px solid var(--vs-border);
    border-bottom-width: 4px;
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
    touch-action: manipulation;
  }
  .tile.in {
    border-color: var(--vs-primary);
  }
  .tile.used {
    background: var(--vs-surface-3);
    border-color: var(--vs-surface-3);
    color: transparent;
    cursor: default;
  }
  .msg {
    font-size: 1.15rem;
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
