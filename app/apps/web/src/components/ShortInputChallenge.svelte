<script lang="ts">
  import { onMount } from "svelte"
  import hotkeys from "hotkeys-js"
  import shuffle from "lodash.shuffle"
  import ChallengePanel from "./ChallengePanel.svelte"
  import Phrase from "./Phrase.svelte"
  import InputFieldWithVirtualKeyboard from "./InputFieldWithVirtualKeyboard/index.svelte"
  import Picture from "./Picture.svelte"
  import { speak, AFTER_CHECK } from "../media/sound"
  import evaluateAnswer from "@librelingo/answer-corrector/src/index"

  export let challenge
  export let registerResult
  export let resolveChallenge
  export let languageName
  export let languageCode
  export let specialCharacters
  export let skipChallenge
  export let skipAllChallenges

  let answer = ""
  let submitted = false
  let correct = null
  let spellingSuggestion = ""
  let picture = shuffle(challenge.pictures)[0]

  $: submitChallenge = () => {
      if (!answer) return
      if (submitted) return

      const validationResults = evaluateAnswer({
          validAnswers: challenge.formInTargetLanguage,
          answer: answer,
      })

      correct = validationResults.correct
      spellingSuggestion = validationResults.suggestion

      registerResult(correct)
      submitted = true
      speak(challenge.audio, AFTER_CHECK)
  }

  $: finishChallenge = () => {
      answer = null
      submitted = false
      resolveChallenge()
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

<form on:submit|preventDefault="{submitChallenge}">
  <!-- Kompakt: Bild klein neben der Frage, damit mit offener Tastatur alles sichtbar bleibt -->
  <div class="aufgabe">
    {#if picture}
      <div class="bild" data-test="short text input illustrations">
        <Picture src={picture} size="3rem" />
      </div>
    {/if}
    <p class="frage">
      Wie heißt
      <Phrase phrase="{challenge.phrase}" />
      auf
      {languageName}?
    </p>
  </div>
  <div class="eingabe">
    <InputFieldWithVirtualKeyboard
      specialCharacters="{specialCharacters}"
      languageCode="{languageCode}"
      disabled="{submitted}"
      bind:value="{answer}"
    />
  </div>

  {#if answer && !submitted}
    <ChallengePanel
      message=""
      buttonText="Prüfen"
      submit
      skipAction="{skipChallenge}"
      skipAllAction="{skipAllChallenges}"
    />
  {/if}

  {#if answer === "" && !submitted}
    <ChallengePanel
      message="{null}"
      buttonText="{null}"
      skipAction="{skipChallenge}"
      skipAllAction="{skipAllChallenges}"
    />
  {/if}

  {#if submitted}
    {#if !correct}
      <ChallengePanel
        message="Leider falsch"
        messageDetail="{`Richtige Antwort: ${challenge.formInTargetLanguage[0]}`}"
        buttonText="Weiter"
        incorrect
        buttonAction="{finishChallenge}"
      />
    {/if}
    {#if correct}
      {#if !spellingSuggestion}
        <ChallengePanel
          message="Richtig! 🎉"
          messageDetail=""
          buttonText="Weiter"
          correct
          buttonAction="{finishChallenge}"
        />
      {/if}

      {#if spellingSuggestion}
        <ChallengePanel
          message="Fast richtig – kleiner Tippfehler!"
          messageDetail="{spellingSuggestion}"
          buttonText="Weiter"
          typo
          buttonAction="{finishChallenge}"
        />
      {/if}
    {/if}
  {/if}
</form>

<style type="text/scss">
  .aufgabe {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    padding: 0.25rem 0 1rem;
  }
  .bild {
    flex: none;
    width: 4.8rem;
  }
  .frage {
    font-size: 1.4rem;
    line-height: 1.3;
  }
  .eingabe {
    max-width: 640px;
    margin: 0 auto;
  }
  @media (min-width: 769px) {
    .frage {
      font-size: 2rem;
    }
    .bild {
      width: 6rem;
    }
  }
</style>
