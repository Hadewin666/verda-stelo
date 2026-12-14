<script lang="ts">
  import Button from "lluis/DeprecatedButton.svelte"
  import Panel from "lluis/Panel.svelte"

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
</script>

<Panel background="{background}">
  <div slot="left" class="left">
    {#if message || messageDetail}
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
  .feedback p {
    margin: 0;
    overflow-wrap: anywhere;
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
