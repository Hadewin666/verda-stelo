<script lang="ts">
  // Memory: Esperanto-Wort und Bedeutung finden
  import { createEventDispatcher, onMount } from "svelte"
  import shuffle from "lodash.shuffle"
  import GameResult from "./GameResult.svelte"
  import Picture from "../Picture.svelte"
  import { saveRecord, sample } from "../../games"
  import sound, { speak } from "../../media/sound"

  export let words = []
  const dispatch = createEventDispatcher()
  const PAIRS = 6

  let cards = []
  let open = []
  let moves = 0
  let found = 0
  let pairs = PAIRS
  let busy = false
  let over = false
  let isRecord = false

  const start = () => {
    // Keine doppelten Bedeutungen, sonst sind zwei Paare austauschbar
    const seen = new Set()
    const unique = shuffle(words).filter((w) => {
      const key = w.de.toLowerCase()
      if (seen.has(key) || seen.has(w.eo)) return false
      seen.add(key)
      seen.add(w.eo)
      return true
    })
    const chosen = sample(unique, PAIRS)
    pairs = chosen.length
    cards = shuffle(
      chosen.flatMap((word, pair) => [
        { id: `${pair}-eo`, pair, kind: "eo", word, shown: false, done: false },
        { id: `${pair}-de`, pair, kind: "de", word, shown: false, done: false },
      ])
    )
    open = []
    moves = 0
    found = 0
    over = false
    isRecord = false
  }

  const flip = (card) => {
    if (busy || card.shown || card.done || over) return
    card.shown = true
    cards = cards
    if (card.kind === "eo") speak(card.word.audio)
    open = [...open, card]
    if (open.length < 2) return
    moves += 1
    const [a, b] = open
    if (a.pair === b.pair) {
      a.done = b.done = true
      open = []
      found += 1
      sound.correct.play()
      cards = cards
      if (found === pairs) {
        isRecord = saveRecord("memory", moves, false)
        setTimeout(() => (over = true), 700)
      }
    } else {
      busy = true
      setTimeout(() => {
        a.shown = b.shown = false
        open = []
        busy = false
        cards = cards
      }, 900)
    }
  }

  onMount(start)
</script>

{#if over}
  <GameResult
    pose={moves <= pairs + 3 ? "jubeln" : "daumen"}
    title="Alle Paare gefunden!"
    text={`${moves} Züge`}
    {isRecord}
    on:again={start}
    on:exit={() => dispatch("exit")}
  />
{:else}
  <div class="game" data-test="memory">
    <p class="progress">{found} von {pairs} Paaren · {moves} Züge</p>
    <div class="grid">
      {#each cards as card (card.id)}
        <button
          type="button"
          class="card"
          class:shown={card.shown || card.done}
          class:done={card.done}
          data-pair={card.pair}
          data-kind={card.kind}
          aria-label={card.shown || card.done ? (card.kind === "eo" ? card.word.eo : card.word.de) : "verdeckte Karte"}
          on:click={() => flip(card)}
        >
          {#if card.shown || card.done}
            {#if card.kind === "eo"}
              <span class="eo">{card.word.eo}</span>
            {:else}
              {#if card.word.picture}<span class="pic"><Picture src={card.word.picture} size="1.5rem" /></span>{/if}
              <span class="de">{card.word.de}</span>
            {/if}
          {:else}
            <span class="back">★</span>
          {/if}
        </button>
      {/each}
    </div>
  </div>
{/if}

<style>
  .game {
    text-align: center;
  }
  .progress {
    margin: 0 0 10px;
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--vs-text-muted);
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    max-width: 460px;
    margin: 0 auto;
  }
  .card {
    font: inherit;
    min-height: 5.2rem;
    padding: 6px;
    border-radius: 12px;
    border: 2px solid var(--vs-border);
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
    touch-action: manipulation;
    transition: transform 0.15s;
  }
  .card:active {
    transform: scale(0.97);
  }
  .card.shown {
    background: var(--vs-surface);
    color: var(--vs-text);
  }
  .card.done {
    border-color: var(--vs-success);
    background: var(--vs-success-soft);
  }
  .back {
    font-size: 1.8rem;
    opacity: 0.6;
  }
  .eo {
    font-weight: 800;
    font-size: 1.05rem;
    overflow-wrap: anywhere;
  }
  .de {
    font-size: 0.85rem;
    overflow-wrap: anywhere;
  }
  .pic {
    width: 34px;
  }
  .pic :global(.emoji) {
    background: none;
  }
</style>
