<script lang="ts">
  // Ergebnis am Ende eines Spiels
  import { createEventDispatcher } from "svelte"
  import Vulpo from "../Vulpo.svelte"

  export let pose = "jubeln"
  export let title = ""
  export let text = ""
  export let isRecord = false

  const dispatch = createEventDispatcher()
</script>

<div class="result" data-test="game result">
  <Vulpo {pose} size="7rem" />
  <h2>{title}</h2>
  {#if text}<p>{text}</p>{/if}
  {#if isRecord}<p class="record">🏆 Neuer Rekord!</p>{/if}
  <div class="buttons">
    <button type="button" class="primary" on:click={() => dispatch("again")}>Noch mal</button>
    <button type="button" on:click={() => dispatch("exit")}>Andere Spiele</button>
  </div>
</div>

<style>
  .result {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 10px 0 20px;
  }
  h2 {
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--vs-primary);
    margin: 6px 0 0;
  }
  p {
    margin: 4px 0 0;
    color: var(--vs-text);
  }
  .record {
    font-weight: 800;
    color: var(--vs-star);
  }
  .buttons {
    display: flex;
    gap: 10px;
    margin-top: 16px;
  }
  button {
    font: inherit;
    font-weight: 700;
    padding: 10px 18px;
    border-radius: 12px;
    border: 2px solid var(--vs-border);
    background: var(--vs-surface);
    color: var(--vs-text);
    cursor: pointer;
  }
  button.primary {
    background: var(--vs-primary);
    border-color: var(--vs-primary);
    color: var(--vs-on-primary);
  }
</style>
