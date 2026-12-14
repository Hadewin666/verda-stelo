<script lang="ts">
  // Manual test: http://localhost:3000/course/test-1/skill/short-input-test-3?testChallenge=86665e4f61fa
  import Button from "../../../../lluis/DeprecatedButton.svelte"
  import HorizontalScroller from "../../../../lluis/HorizontalScroller.svelte"

  export let characters: Array<string>
  export let handleVirtualKey
</script>

<div class="virtual-keyboard">
  <HorizontalScroller>
    <slot>
      <div class="keys">
        {#each characters as character}
          <Button
            style="key"
            tabIndex={-1}
            size="small"
            on:click={handleVirtualKey(character)}
          >
            {character}
          </Button>
        {/each}
      </div>
    </slot>
  </HorizontalScroller>
</div>

<style type="text/scss">
  /* Sonderzeichen direkt unter dem Eingabefeld (nicht mehr am Bildschirmrand
     fixiert, sonst ueberdecken sie die Buttons unten) */
  .virtual-keyboard {
    margin-top: 0.8em;
  }

  .virtual-keyboard .keys {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }

  .virtual-keyboard .keys :global(button) {
    min-width: 44px;
    min-height: 44px;
    font-size: 1.2rem;
    margin: 0;
    touch-action: manipulation;
  }
</style>
