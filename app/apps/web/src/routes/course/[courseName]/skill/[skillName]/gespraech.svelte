<script lang="ts" context="module">
  import { get_dialogue } from "../../../../../course-client"

  export async function preload(page) {
    const { skillName, courseName } = page.params
    return await get_dialogue({ courseName, skillName })
  }
</script>

<script lang="ts">
  // Wechselgespraech einer Lektion zum Mitlesen und Anhoeren
  import { onDestroy } from "svelte"
  import NavBar from "../../../../../components/NavBar.svelte"
  import Vulpo from "../../../../../components/Vulpo.svelte"
  import DialogueBubble from "../../../../../components/DialogueBubble.svelte"
  import { playSequence, stopVoice } from "../../../../../media/sound"
  import { prefs } from "../../../../../prefs"

  export let courseName
  export let skillName
  export let skillTitle
  export let hasIntroduction = false
  export let dialogue = null

  let showGerman = false
  let playing = -1

  const sideOf = (who) =>
    (dialogue.people.find((person) => person.name === who) || {}).side || "left"

  const playAll = () => {
    if (playing >= 0) {
      stopVoice()
      return
    }
    playSequence(
      dialogue.lines.map((line) => line.audio),
      (index) => {
        playing = index
        if (index >= 0) {
          const el = document.querySelectorAll("[data-test='dialogue line']")[index]
          if (el && el.scrollIntoView) el.scrollIntoView({ block: "nearest", behavior: "smooth" })
        }
      }
    )
  }

  onDestroy(() => {
    if (playing >= 0) stopVoice()
  })

  $: practice = `course/${courseName}/skill/${skillName}`
</script>

<svelte:head>
  <title>Gespräch: {skillTitle} – Verda Stelo</title>
</svelte:head>

<NavBar />

<main class="page">
  {#if dialogue}
    <header class="head">
      <Vulpo pose="zeigen" size="4.2rem" />
      <div>
        <div class="kicker">💬 Gespräch · {skillTitle}</div>
        <h1>{dialogue.title}</h1>
        <div class="people">
          {#each dialogue.people as person}
            <span class="person {person.side}">{person.name}</span>
          {/each}
        </div>
      </div>
    </header>

    <div class="controls">
      {#if $prefs.sound}
        <button type="button" class="control primary" data-test="play dialogue" on:click={playAll}>
          {playing >= 0 ? "⏹ Anhalten" : "▶ Alles anhören"}
        </button>
      {/if}
      <button
        type="button"
        class="control"
        aria-pressed={showGerman}
        data-test="toggle german"
        on:click={() => (showGerman = !showGerman)}
      >
        {showGerman ? "Deutsch ausblenden" : "Deutsch anzeigen"}
      </button>
    </div>
    <p class="hint">Tippe auf ein unterstrichenes Wort für die Übersetzung oder auf 🔊 zum Anhören.</p>

    <div class="chat">
      {#each dialogue.lines as line, i}
        <DialogueBubble {line} side={sideOf(line.who)} {showGerman} active={playing === i} />
      {/each}
    </div>

    <div class="next">
      <a class="button-like primary" href={practice}>Lektion üben</a>
      <a class="button-like" href={`${practice}/quiz`}>⭐ Quiz</a>
      {#if hasIntroduction}
        <a class="button-like" href={`${practice}/introduction`}>📖 Erklärung</a>
      {/if}
      <a class="button-like" href={`course/${courseName}`}>Zur Übersicht</a>
    </div>
  {:else}
    <p>Für diese Lektion gibt es noch kein Gespräch.</p>
    <a class="button-like" href={`course/${courseName}`}>Zur Übersicht</a>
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
  .kicker {
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--vs-text-muted);
  }
  h1 {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--vs-primary);
    margin: 0;
    line-height: 1.2;
  }
  .people {
    display: flex;
    gap: 6px;
    margin-top: 4px;
  }
  .person {
    font-size: 0.75rem;
    font-weight: 700;
    padding: 1px 8px;
    border-radius: 99px;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
  }
  .person.right {
    background: var(--vs-accent);
  }
  .controls {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 14px 0 4px;
  }
  .control {
    font: inherit;
    font-weight: 700;
    padding: 8px 14px;
    border-radius: 99px;
    border: 2px solid var(--vs-border);
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
  }
  .control.primary {
    border-color: var(--vs-primary);
    background: var(--vs-primary);
    color: var(--vs-on-primary);
  }
  .control[aria-pressed="true"] {
    border-color: var(--vs-primary);
    color: var(--vs-primary);
  }
  .hint {
    font-size: 0.8rem;
    color: var(--vs-text-muted);
    margin: 4px 0 8px;
  }
  .chat {
    padding: 4px 0 8px;
  }
  .next {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 18px;
  }
  .button-like {
    display: inline-block;
    padding: 9px 16px;
    border-radius: 12px;
    border: 2px solid var(--vs-border);
    background: var(--vs-surface);
    color: var(--vs-text);
    font-weight: 700;
    text-decoration: none;
  }
  .button-like.primary {
    background: var(--vs-primary);
    border-color: var(--vs-primary);
    color: var(--vs-on-primary);
  }
</style>
