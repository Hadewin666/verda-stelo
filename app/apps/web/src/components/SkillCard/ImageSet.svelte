<script lang="ts">
  export let imageSet
  export let completed
  export let stale
  $: isEmoji = imageSet && imageSet.length && !/^[A-Za-z0-9_.-]+$/.test(imageSet[0])
</script>

{#if isEmoji}
  <div class="emoji-set" class:completed class:stale aria-hidden="true">
    {#each imageSet.slice(0, 3) as emoji, i}
      <span class={`e${i}`}>{emoji}</span>
    {/each}
  </div>
{:else}
  <figure class="image image-set is-96x96" class:completed class:stale>
    <img src="{`images/${imageSet[0]}_tinier.jpg`}" alt="" />
    <img src="{`images/${imageSet[1]}_tinier.jpg`}" alt="" />
    <img src="{`images/${imageSet[2]}_tiny.jpg`}" alt="" />
  </figure>
{/if}

<style type="text/scss">
  @import "../../variables";

  .emoji-set {
    position: relative;
    width: 96px;
    height: 96px;
    background: #f7f4ef;
    border-radius: 14px;
  }
  .emoji-set span {
    position: absolute;
    font-size: 2.3rem;
    line-height: 1;
  }
  .emoji-set .e0 { left: 8px; top: 6px; }
  .emoji-set .e1 { right: 8px; top: 26px; }
  .emoji-set .e2 { left: 22px; bottom: 6px; }
  .emoji-set.stale,
  .emoji-set.completed {
    background: rgba(255, 255, 255, 0.85);
  }

  .image-set {
    position: relative;
    overflow: hidden;
  }

  .image-set img {
    left: 15%;
    top: 15%;
    width: 70%;
    position: absolute;
  }

  .image-set img:first-child {
    position: absolute;
    left: 0;
    top: 0;
  }

  .image-set img:last-child {
    position: absolute;
    left: 30%;
    top: 30%;
  }

  .stale,
  .completed {
    img {
      box-sizing: border-box;
      border: 1px solid rgba($white, 0.3);
    }
  }
</style>
