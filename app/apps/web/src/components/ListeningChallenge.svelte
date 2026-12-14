<script lang="ts">
  import evaluateAnswer from "@librelingo/answer-corrector/src/index"
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import ChallengePanel from "./ChallengePanel.svelte"
  import Icon from "lluis/Icon.svelte"
  import InputFieldWithVirtualKeyboard from "./InputFieldWithVirtualKeyboard/index.svelte"
  import { playAudio } from "../media/sound"
  import Button from "lluis/DeprecatedButton.svelte"
  import Column from "lluis/Column.svelte"
  import Columns from "lluis/Columns.svelte"

  export let challenge
  export let registerResult
  export let resolveChallenge
  export let languageCode
  export let specialCharacters
  export let skipChallenge
  export let skipAllChallenges
  export let skipAllVoice

  let answer = ""
  let submitted = false
  let correct = null
  let spellingSuggestion = ""

  $: submitChallenge = () => {
      if (!answer) return
      if (submitted) return
      const form = challenge.answer
      const result = evaluateAnswer({ validAnswers: [form], answer })
      correct = result.correct
      spellingSuggestion = result.suggestion

      registerResult(correct)
      submitted = true
  }

  $: finishChallenge = () => {
      answer = null
      submitted = false
      resolveChallenge()
  }

  const playChallengeVoice = () => playAudio("voice", challenge.audio)

  onMount(() => {
      playChallengeVoice()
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

<form on:submit|preventDefault="{submitChallenge}">
  <div class="section">
    <p class="is-size-1 is-size-2-tablet is-size-4-mobile has-text-centered">
      Schreib, was du hörst
    </p>
  </div>

  <Columns>
    <Column size="1">
      <Button size="large" style="primary" on:click="{playChallengeVoice}">
        <Icon icon="volume-up" />
      </Button>
    </Column>
    <Column>
      <InputFieldWithVirtualKeyboard
        specialCharacters="{specialCharacters}"
        languageCode="{languageCode}"
        disabled="{submitted}"
        bind:value="{answer}"
      />
    </Column>
  </Columns>

  {#if answer && !submitted}
    <ChallengePanel
      message=""
      buttonText="Prüfen"
      submit
      skipAction="{skipChallenge}"
      skipAllAction="{skipAllChallenges}"
      skipAllVoice="{skipAllVoice}"
    />
  {/if}

  {#if answer === "" && !submitted}
    <ChallengePanel
      message="{null}"
      buttonText="{null}"
      skipAction="{skipChallenge}"
      skipAllAction="{skipAllChallenges}"
      skipAllVoice="{skipAllVoice}"
    />
  {/if}

  {#if submitted}
    {#if !correct}
      <ChallengePanel
        message="Leider falsch"
        messageDetail="{`Richtige Antwort: ${challenge.answer}`}"
        buttonText="Weiter"
        incorrect
        buttonAction="{finishChallenge}"
      />
    {/if}

    {#if correct}
      {#if !spellingSuggestion}
        <ChallengePanel
          message="Richtig! 🎉"
          messageDetail="{`Bedeutung: „${challenge.meaning}“`}"
          buttonText="Weiter"
          correct
          buttonAction="{finishChallenge}"
        />
      {/if}

      {#if spellingSuggestion}
        <ChallengePanel
          message="Fast richtig – kleiner Tippfehler!"
          messageDetail="{spellingSuggestion ||
            `Bedeutung: „${challenge.meaning}“`}"
          buttonText="Weiter"
          typo
          buttonAction="{finishChallenge}"
        />
      {/if}
    {/if}
  {/if}
</form>
