<script lang="ts">
  import Button from "lluis/DeprecatedButton.svelte"
  import Panel from "lluis/Panel.svelte"
  import Vulpo from "./Vulpo.svelte"
  import { pick, PRAISE, PRAISE_POSES, COMFORT, COMFORT_POSES } from "../vulpo"

  export let buttonText
  export let buttonAction = null
  export let correct = false
  export let incorrect = false
  export let typo = false
  export let message
  export let messageDetail = null
  export let submit = null
  export let skipAction = null
  export let skipAllAction = null
  export let skipAllVoice = null

  let background: "default" | "success" | "failure" | "info" = (() => {
      if (correct) {
          return "success"
      }
      if (incorrect) {
          return "failure"
      }
      if (typo) {
          return "info"
      }

      return "default"
  })()

  // Vulpo lobt, troestet oder zwinkert (einmal pro Antwort ausgewuerfelt)
  const vulpo = correct
      ? { pose: pick(PRAISE_POSES), text: pick(PRAISE) }
      : incorrect
          ? { pose: pick(COMFORT_POSES), text: pick(COMFORT) }
          : typo
              ? { pose: "daumen", text: message }
              : null
</script>

<Panel background="{background}">
  <div slot="left" class="left">
    {#if vulpo}
      <div class="feedback with-vulpo" data-test="feedback">
        <div class="vulpo-mini"><Vulpo pose={vulpo.pose} size="3.3rem" /></div>
        <div>
          <b>{vulpo.text}</b>
          {#if incorrect && messageDetail}
            <p class="solution">{messageDetail.replace(/^Richtige Antwort: /, "")}</p>
          {:else if messageDetail}
            <p>{messageDetail}</p>
          {/if}
        </div>
      </div>
    {:else if message || messageDetail}
      <div class="feedback">
        {#if message}<b>{message}</b>{/if}
        {#if messageDetail}<p>{messageDetail}</p>{/if}
      </div>
    {/if}
    {#if skipAction || skipAllAction || skipAllVoice}
      <div class="actions">
        {#if skipAction}
          <Button size="small" on:click="{skipAction}">Überspringen</Button>
        {/if}
        {#if skipAllVoice}
          <Button size="small" on:click="{skipAllVoice}">Kann gerade nicht hören</Button>
        {/if}
        {#if skipAllAction}
          <Button size="small" on:click="{skipAllAction}">Abbrechen</Button>
        {/if}
      </div>
    {/if}
  </div>

  <div slot="right" class="right">
    {#if buttonAction}
      <Button style="primary" type="submit" on:click="{buttonAction}">
        {buttonText}
      </Button>
    {/if}
    {#if submit}
      <Button style="primary" type="submit">Prüfen</Button>
    {/if}
  </div>
</Panel>

<style>
  .left {
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 6px;
    min-width: 0;
  }
  .feedback b {
    font-size: 1.15rem;
  }
  .with-vulpo {
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .vulpo-mini {
    flex: none;
    animation: hop 0.45s ease-out;
  }
  @keyframes hop {
    0% {
      transform: translateY(14px) scale(0.85);
      opacity: 0;
    }
    70% {
      transform: translateY(-3px) scale(1.03);
      opacity: 1;
    }
    100% {
      transform: none;
    }
  }
  .feedback p {
    margin: 0;
    overflow-wrap: anywhere;
  }
  .feedback p.solution {
    font-weight: 700;
    font-size: 1.1rem;
    color: var(--vs-text);
  }
  .actions {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
  }
  .actions :global(button) {
    margin: 0;
  }
  .right {
    display: flex;
    align-items: center;
    padding-left: 12px;
  }
</style>
