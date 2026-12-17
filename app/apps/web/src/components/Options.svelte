<script lang="ts">
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import Option from "../components/Option.svelte"
  import { speak } from "../media/sound"
  import { isQuizMode } from "../quizContext"
  export let options
  export let selectedOption
  export let disabled
  // Im Quiz liest das Antippen nicht vor
  const quiz = isQuizMode()

  onMount(() => {
      hotkeys.unbind("1,2,3")
      hotkeys("1,2,3", (_, { key }) => {
          if (disabled) return
          selectedOption = parseInt(key) - 1
      })
  })
</script>

<ul class="options">
  {#each options as { formInTargetLanguage, correct, fake, audio }, i}
    <!-- Antippen liest den Satz vor (Klick aufs Radio selbst ignorieren, sonst doppelt) -->
    <!-- svelte-ignore a11y-click-events-have-key-events -->
    <label
      for="{i.toString()}"
      class:fake="{fake && true}"
      on:click="{(event) => !quiz && event.target.tagName !== 'INPUT' && speak(audio)}"
    >
      <input
        type="radio"
        bind:group="{selectedOption}"
        value="{i}"
        name="{i.toString()}"
        id="{i.toString()}"
        disabled="{disabled}"
      />
      <Option
        correct="{correct}"
        active="{selectedOption === i}"
        inactive="{selectedOption !== null && selectedOption !== i}"
        formInTargetLanguage="{formInTargetLanguage}"
      />
    </label>
  {/each}
</ul>

<style type="text/scss">
  @import "../variables";

  .options {
    list-style: none;
    padding-top: 1.5em;
    margin: 0;
    margin-left: -0.5em;
    margin-right: -0.5em;
    user-select: none;
  }
  input {
    margin-right: 5px;
    cursor: pointer;
  }
  label {
    display: flex;
    align-items: center;
  }
</style>
