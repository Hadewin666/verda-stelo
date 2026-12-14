<script lang="ts">
  import { createEventDispatcher, onMount } from "svelte"
  import { prefs, setPref } from "../prefs"

  const dispatch = createEventDispatcher()
  const close = () => dispatch("close")

  onMount(() => {
    const onKey = (event) => {
      if (event.key === "Escape") close()
    }
    window.addEventListener("keydown", onKey)
    return () => window.removeEventListener("keydown", onKey)
  })
</script>

<!-- svelte-ignore a11y-click-events-have-key-events -->
<div class="backdrop" on:click|self={close} data-test="settings">
  <div class="dialog" role="dialog" aria-modal="true" aria-labelledby="settings-title">
    <h2 id="settings-title">Einstellungen</h2>

    <label class="option">
      <span class="text">
        <span class="title">🔊 Ton</span>
        <span class="hint">
          Soundeffekte und Sprachausgabe. Ausgeschaltet kommen keine
          Höraufgaben.
        </span>
      </span>
      <input
        type="checkbox"
        class="switch"
        data-test="setting sound"
        checked={$prefs.sound}
        on:change={(event) => setPref("sound", event.target.checked)}
      />
    </label>

    <label class="option">
      <span class="text">
        <span class="title">⌨️ Esperanto-Tastatur</span>
        <span class="hint">
          Du kannst ĉ, ĝ, ĥ, ĵ, ŝ und ŭ direkt tippen. Die Leiste mit den
          Sonderzeichen wird ausgeblendet.
        </span>
      </span>
      <input
        type="checkbox"
        class="switch"
        data-test="setting keyboard"
        checked={$prefs.esperantoKeyboard}
        on:change={(event) => setPref("esperantoKeyboard", event.target.checked)}
      />
    </label>

    <button type="button" class="done" on:click={close}>Fertig</button>
  </div>
</div>

<style>
  .backdrop {
    position: fixed;
    inset: 0;
    z-index: 1000;
    background: rgba(0, 0, 0, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }
  .dialog {
    background: white;
    color: #222;
    border-radius: 14px;
    padding: 20px 18px 16px;
    width: 100%;
    max-width: 440px;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.25);
  }
  h2 {
    font-size: 1.3rem;
    font-weight: 700;
    margin: 0 0 12px;
  }
  .option {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    padding: 12px 0;
    border-top: 1px solid #ece7df;
    cursor: pointer;
  }
  .text {
    display: flex;
    flex-direction: column;
    gap: 2px;
  }
  .title {
    font-weight: 600;
  }
  .hint {
    font-size: 0.85rem;
    color: #666;
  }
  .switch {
    appearance: none;
    -webkit-appearance: none;
    flex: none;
    width: 50px;
    height: 28px;
    border-radius: 14px;
    background: #ccc;
    position: relative;
    cursor: pointer;
    transition: background 0.2s;
    margin: 0;
  }
  .switch::after {
    content: "";
    position: absolute;
    top: 3px;
    left: 3px;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: white;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
    transition: transform 0.2s;
  }
  .switch:checked {
    background: #3d9970;
  }
  .switch:checked::after {
    transform: translateX(22px);
  }
  .switch:focus-visible {
    outline: 2px solid #325f74;
    outline-offset: 2px;
  }
  .done {
    display: block;
    width: 100%;
    margin-top: 12px;
    padding: 10px;
    border: none;
    border-radius: 10px;
    background: #325f74;
    color: white;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
  }
</style>
