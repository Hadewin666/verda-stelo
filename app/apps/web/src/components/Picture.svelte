<script lang="ts">
  // Zeigt entweder eine Bilddatei (images/...) oder ein Emoji an
  export let src: string
  export let size = "4.5rem"
  $: isFile = /\.(jpe?g|png|svg|webp|gif)$/i.test(src || "")
</script>

{#if isFile}
  <img src={`images/${src}`} alt="" />
{:else if src}
  <div class="emoji" style={`font-size: ${size}`} aria-hidden="true">{src}</div>
{/if}

<style>
  .emoji {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    aspect-ratio: 1 / 1;
    line-height: 1;
    background: var(--vs-surface-2);
    border-radius: 8px;
    user-select: none;
  }
</style>
