<script lang="ts">
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import Options from "../Options.svelte"
  import ChallengePanel from "../ChallengePanel.svelte"
  import { prepareChallenge } from "../../logic"
  import { speak, AFTER_CHECK } from "../../media/sound"

  export let currentChallenge
  export let alternativeChallenges
  export let resolveChallenge
  export let registerResult
  export let skipChallenge
  export let skipAllChallenges

  let selectedOption = null
  let submitted = false

  $: options = prepareChallenge({
      currentChallenge,
      alternativeChallenges,
      typeToSelect: "options",
  })

  $: finishChallenge = () => {
      selectedOption = null
      submitted = false
      resolveChallenge()
  }

  $: submitChallenge = () => {
      if (selectedOption === null || submitted || !options[selectedOption]) return
      registerResult(options[selectedOption].correct)
      submitted = true
      if (!options[selectedOption].correct) speak(currentChallenge.audio, AFTER_CHECK)
  }

  onMount(() => {
      hotkeys.unbind("enter")
      hotkeys("enter", () => {
          if (submitted) {
              finishChallenge()
          } else {
              submitChallenge()
          }
      })
  })
</script>

<p class="is-size-1 is-size-2-tablet is-size-4-mobile has-text-centered">
  Welcher Satz bedeutet<br />
  <strong data-test="meaning-in-source-language">{currentChallenge.meaningInSourceLanguage}</strong>
</p>

<form on:submit|preventDefault="{submitChallenge}">
  <Options {options} bind:selectedOption disabled="{submitted}" />

  {#if !submitted && selectedOption !== null}
    <ChallengePanel
      message=""
      buttonText="Prüfen"
      submit
      skipAction="{skipChallenge}"
      skipAllAction="{skipAllChallenges}" />
  {/if}

  {#if !submitted && selectedOption === null}
    <ChallengePanel message="" buttonText="" skipAction="{skipChallenge}" skipAllAction="{skipAllChallenges}" />
  {/if}

  {#if submitted}
    {#if options[selectedOption].correct}
      <ChallengePanel
        message="Richtig! 🎉"
        buttonText="Weiter"
        correct
        buttonAction="{finishChallenge}" />
    {/if}
    {#if !options[selectedOption].correct}
      <ChallengePanel
        message="Leider falsch"
        messageDetail="{`Richtige Antwort: ${currentChallenge.formInTargetLanguage}`}"
        buttonText="Weiter"
        incorrect
        buttonAction="{finishChallenge}" />
    {/if}
  {/if}
</form>
