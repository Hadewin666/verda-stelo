<script lang="ts">
  // Eine Sprechblase im Wechselgespraech
  import Phrase from "./Phrase.svelte"
  import { speak } from "../media/sound"

  export let line = null // { who, text, de, audio, phrase }
  export let side = "left"
  export let showGerman = false
  export let active = false
  export let placeholder = false
  export let who = ""

  const initial = (name) => (name || "?").slice(0, 1).toUpperCase()
  $: name = line ? line.who : who
</script>

<div class="row {side}" class:active data-test="dialogue line">
  <div class="avatar" aria-hidden="true">{initial(name)}</div>
  <div class="bubble" class:placeholder>
    <div class="name">{name}</div>
    {#if placeholder}
      <div class="dots" aria-label="Antwort fehlt">· · ·</div>
    {:else}
      <div class="text">
        <Phrase phrase={line.phrase} />
        {#if line.audio}
          <button
            type="button"
            class="play"
            title="Anhören"
            aria-label="Anhören"
            on:click={() => speak(line.audio)}>🔊</button
          >
        {/if}
      </div>
      {#if showGerman}
        <div class="de">{line.de}</div>
      {/if}
    {/if}
  </div>
</div>

<style>
  .row {
    display: flex;
    align-items: flex-end;
    gap: 8px;
    margin: 10px 0;
  }
  .row.right {
    flex-direction: row-reverse;
  }
  .avatar {
    flex: none;
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.95rem;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
  }
  .right .avatar {
    background: var(--vs-accent);
  }
  .bubble {
    max-width: min(80%, 520px);
    padding: 8px 12px 10px;
    border-radius: 16px 16px 16px 4px;
    background: var(--vs-surface);
    box-shadow: var(--vs-shadow);
    transition: box-shadow 0.2s, transform 0.2s;
  }
  .right .bubble {
    border-radius: 16px 16px 4px 16px;
    background: var(--vs-primary-soft);
  }
  .active .bubble {
    box-shadow: var(--vs-shadow), 0 0 0 3px var(--vs-accent);
    transform: scale(1.02);
  }
  .bubble.placeholder {
    background: transparent;
    box-shadow: none;
    border: 2px dashed var(--vs-border);
  }
  .name {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--vs-text-muted);
    margin-bottom: 2px;
  }
  .text {
    font-size: 1.15rem;
    line-height: 1.45;
    color: var(--vs-text);
  }
  .text :global(.phrase) {
    font-weight: 600;
  }
  /* dezentere Markierung als in den Aufgaben, sonst ist alles unterstrichen */
  .text :global(.phrase span.has-tooltip-bottom) {
    text-decoration-color: var(--vs-border) !important;
    text-underline-offset: 3px;
  }
  .play {
    border: none;
    background: none;
    padding: 0 0 0 4px;
    font-size: 1rem;
    cursor: pointer;
    vertical-align: baseline;
  }
  .de {
    margin-top: 4px;
    font-size: 0.9rem;
    color: var(--vs-text-muted);
    font-style: italic;
  }
  .dots {
    font-size: 1.3rem;
    letter-spacing: 0.2em;
    color: var(--vs-text-muted);
    padding: 0 8px;
  }
</style>
