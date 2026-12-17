<script lang="ts">
  import { speak } from "../media/sound"
  import { isQuizMode } from "../quizContext"
  export let phrase
  // Im Quiz keine Uebersetzungen beim Antippen
  const quiz = isQuizMode()
</script>

<b class="phrase">
  {#each phrase as { word, definition, audio }, i}
    <!-- echtes Leerzeichen zwischen den Woertern, damit lange Saetze umbrechen -->
    {#if i > 0}{" "}{/if}
    {#if definition && !quiz}
      <!-- svelte-ignore a11y-click-events-have-key-events -->
      <span
        class="has-tooltip-bottom"
        class:speakable="{audio}"
        data-tooltip="{definition}"
        on:click="{() => speak(audio)}">{word}</span
      >
    {:else}<span>{word}</span>{/if}
  {/each}
</b>

<style type="text/scss">
  @import "../variables";

  .phrase span {
    margin: 0 0.05em;

    &.has-tooltip-bottom {
      text-decoration: dotted underline var(--vs-primary);
    }

    &.speakable {
      cursor: pointer;
    }

    &:first-child {
      margin-left: 0;
    }
    &:last-child {
      margin-left: 0;
    }
  }
</style>
