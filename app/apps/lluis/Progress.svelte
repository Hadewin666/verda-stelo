<script>
  export let value = 0.0
  export let max = 1.0
</script>

<progress {value} {max}>
  {value * 100}%
</progress>

<style>
  progress {
    appearance: none;
    display: block;
    width: 100%;
    height: 1rem;
    border-radius: 6px;
    overflow: hidden;
    border: none;
    background-color: var(--vs-surface-3);
    padding: 0;
  }

  progress::-webkit-progress-bar {
    background-color: var(--vs-surface-3);
  }

  progress::-webkit-progress-value {
    background-color: var(--vs-primary);
    border-radius: 6px;
  }

  progress::-moz-progress-bar {
    background-color: var(--vs-primary);
    border-radius: 6px;
  }
</style>
