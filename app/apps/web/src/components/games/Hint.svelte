<script lang="ts">
  // Hinweis im Spiel: Bild und deutsche Bedeutung
  import Picture from "../Picture.svelte"
  export let word
</script>

<div class="hint">
  {#if word.picture}
    <div class="pic"><Picture src={word.picture} size="2.2rem" /></div>
  {/if}
  <div class="de">{word.de}</div>
</div>

<style>
  .hint {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    margin: 6px 0 14px;
  }
  .pic {
    width: 56px;
    flex: none;
  }
  .de {
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--vs-text);
  }
</style>
