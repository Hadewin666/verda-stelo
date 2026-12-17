<script lang="ts" context="module">
  export async function preload(page) {
    const { courseName } = page.params
    return { courseName }
  }
</script>

<script lang="ts">
  // Minispiele mit den Woertern aus den begonnenen Lektionen
  import { onMount } from "svelte"
  import NavBar from "../../../components/NavBar.svelte"
  import Vulpo from "../../../components/Vulpo.svelte"
  import Hangman from "../../../components/games/Hangman.svelte"
  import WordSalad from "../../../components/games/WordSalad.svelte"
  import Memory from "../../../components/games/Memory.svelte"
  import Race from "../../../components/games/Race.svelte"
  import { get_wordlist } from "../../../course-client"
  import { loadSkillStats, startedIds } from "../../../utils/progress"
  import { gameRecords, pickWords } from "../../../games"

  export let courseName

  const GAMES = [
    { key: "galgen", icon: "🪢", name: "Galgenmännchen", text: "Errate das Wort Buchstabe für Buchstabe.", unit: "Wörter am Stück", component: Hangman },
    { key: "wortsalat", icon: "🔤", name: "Wortsalat", text: "Bring die Buchstaben in die richtige Reihenfolge.", unit: "Punkte", component: WordSalad },
    { key: "memory", icon: "🃏", name: "Memory", text: "Finde Wort und Bedeutung.", unit: "Züge", component: Memory },
    { key: "rennen", icon: "⏱️", name: "60-Sekunden-Rennen", text: "So viele Wörter wie möglich in einer Minute.", unit: "Punkte", component: Race },
  ]

  const lessons = get_wordlist(courseName)
  let words = []
  let fallback = false
  let loaded = false
  let current = null

  onMount(async () => {
    const stats = await loadSkillStats(lessons.map((lesson) => lesson.id))
    ;({ words, fallback } = pickWords(lessons, startedIds(stats)))
    loaded = true
  })

  $: game = GAMES.find((g) => g.key === current)
</script>

<svelte:head>
  <title>Spiele – Verda Stelo</title>
</svelte:head>

<NavBar />

<main class="page">
  {#if game}
    <div class="game-head">
      <button type="button" class="back" on:click={() => (current = null)}>‹ Spiele</button>
      <h1 class="game-title">{game.icon} {game.name}</h1>
    </div>
    {#key current}
      <svelte:component this={game.component} {words} on:exit={() => (current = null)} />
    {/key}
  {:else}
    <header class="head">
      <Vulpo pose="held" size="4.4rem" />
      <div>
        <h1>Spiele</h1>
        {#if loaded}
          <p class="sub">
            {#if fallback}
              Mit den Wörtern der ersten Lektionen. Je mehr du lernst, desto mehr Wörter kommen dazu.
            {:else}
              Mit {words.length} Wörtern aus deinen Lektionen.
            {/if}
          </p>
        {/if}
      </div>
    </header>

    <div class="games">
      {#each GAMES as g}
        <button type="button" class="card" data-test={`game ${g.key}`} disabled={!loaded} on:click={() => (current = g.key)}>
          <span class="icon">{g.icon}</span>
          <span class="text">
            <span class="name">{g.name}</span>
            <span class="desc">{g.text}</span>
            {#if $gameRecords[g.key] && $gameRecords[g.key].best !== null}
              <span class="record">🏆 Rekord: {$gameRecords[g.key].best} {g.unit}</span>
            {/if}
          </span>
          <span class="go">›</span>
        </button>
      {/each}
    </div>
  {/if}
</main>

<style>
  .page {
    max-width: 680px;
    margin: 0 auto;
    padding: 14px 14px 40px;
  }
  .head {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  h1 {
    font-size: 1.7rem;
    font-weight: 800;
    color: var(--vs-primary);
    margin: 0;
  }
  .sub {
    margin: 0;
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .games {
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-top: 16px;
  }
  .card {
    font: inherit;
    display: flex;
    align-items: center;
    gap: 14px;
    width: 100%;
    padding: 14px 16px;
    text-align: left;
    border: none;
    border-radius: 14px;
    background: var(--vs-surface);
    box-shadow: var(--vs-shadow);
    color: var(--vs-text);
    cursor: pointer;
  }
  .card:hover,
  .card:active {
    background: var(--vs-primary-soft);
  }
  .icon {
    font-size: 2rem;
    flex: none;
  }
  .text {
    flex: 1;
    display: flex;
    flex-direction: column;
    min-width: 0;
  }
  .name {
    font-weight: 800;
    font-size: 1.1rem;
  }
  .desc {
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .record {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--vs-star);
    margin-top: 2px;
  }
  .go {
    font-size: 1.5rem;
    color: var(--vs-text-muted);
  }
  .game-head {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 8px;
  }
  .game-title {
    font-size: 1.3rem;
  }
  .back {
    font: inherit;
    font-weight: 700;
    border: none;
    background: var(--vs-surface-2);
    color: var(--vs-text);
    border-radius: 99px;
    padding: 5px 12px;
    cursor: pointer;
  }
</style>
