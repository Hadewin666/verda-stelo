<script lang="ts">
  export let background: "default" | "success" | "failure" | "info" = "default"
</script>

<div class="panel" data-background={background}>
  <div class="content">
    <slot name="left" />
    <slot name="right" />
  </div>
</div>

<style type="text/scss">
  .panel {
    position: fixed;
    display: block;
    left: 0;
    bottom: 0;
    right: 0;
    padding: var(--deprecated-spacing-medium);
    border-top: 1px solid var(--vs-border);
    color: var(--vs-text);
    z-index: 20;

    &[data-background="default"] {
      background: var(--vs-surface);
    }

    &[data-background="success"] {
      background: var(--vs-success-soft);
      border-top-color: var(--vs-success);
      color: var(--vs-success);
    }

    &[data-background="failure"] {
      background: var(--vs-danger-soft);
      border-top-color: var(--vs-danger);
      color: var(--vs-danger);
    }

    &[data-background="info"] {
      background: var(--vs-warning-soft);
      border-top-color: var(--vs-warning);
      color: var(--vs-warning);
    }

    .content {
      display: flex;
      max-width: 960px;
      margin: auto;

      :global([slot="left"]) {
        flex-grow: 1;
      }

      :global([slot="right"]) {
        flex-grow: 0;
      }
    }
  }
</style>
