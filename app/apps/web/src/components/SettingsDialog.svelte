<script lang="ts">
  import { createEventDispatcher, onMount } from "svelte"
  import { prefs, setPref } from "../prefs"
  import { daily, setGoal, GOAL_OPTIONS } from "../daily"

  import { erstelleSicherung, ladeSicherung } from "../utils/sicherung"

  const dispatch = createEventDispatcher()
  const close = () => dispatch("close")

  // Nur in der Android-App vorhanden: Bruecke zur taeglichen Erinnerung
  let bridge = null
  let reminder = null
  const REMINDER_HOURS = Array.from({ length: 17 }, (_, i) => i + 6)
  const THEMES = [
    ["auto", "Automatisch"],
    ["light", "Hell"],
    ["dark", "Dunkel"],
  ]

  const loadReminder = () => {
    if (!bridge) return
    try {
      reminder = JSON.parse(bridge.getReminder())
    } catch {
      reminder = null
    }
  }

  const saveReminder = (enabled, hour) => {
    if (!bridge) return
    try {
      bridge.setReminder(Boolean(enabled), Number(hour), 0)
    } catch {
      // ignorieren
    }
    loadReminder()
    // Die Berechtigungsabfrage laeuft asynchron, danach neu einlesen
    setTimeout(loadReminder, 1500)
  }

  // Lernstand sichern und uebertragen
  let dateiFeld
  let meldung = ""
  let fehler = false
  let beschaeftigt = false

  const melde = (text, istFehler = false) => {
    meldung = text
    fehler = istFehler
  }

  const sichern = async () => {
    beschaeftigt = true
    try {
      const { name, inhalt } = await erstelleSicherung()
      if (bridge && bridge.saveFile) {
        // In der Android-App fragt das System, wohin die Datei soll
        bridge.saveFile(name, inhalt)
        melde("")
      } else {
        const url = URL.createObjectURL(
          new Blob([inhalt], { type: "application/json" })
        )
        const link = document.createElement("a")
        link.href = url
        link.download = name
        document.body.appendChild(link)
        link.click()
        link.remove()
        setTimeout(() => URL.revokeObjectURL(url), 60000)
        melde(`Gesichert als ${name} (im Download-Ordner).`)
      }
    } catch {
      melde("Das Sichern hat nicht geklappt.", true)
    }
    beschaeftigt = false
  }

  const laden = async (event) => {
    const feld = event.target
    const datei = feld.files && feld.files[0]
    if (!datei) return
    beschaeftigt = true
    try {
      const anzahl = await ladeSicherung(await datei.text())
      melde(
        `Geladen: ${anzahl} ${anzahl === 1 ? "Lektion" : "Lektionen"} mit Lernstand.`
      )
      // Neu laden, damit Kurs, Serie und Statistik den neuen Stand zeigen
      setTimeout(() => window.location.reload(), 1500)
    } catch (err) {
      melde(err.message || "Das Laden hat nicht geklappt.", true)
      beschaeftigt = false
    }
    feld.value = ""
  }

  onMount(() => {
    bridge = window.VerdaStelo || null
    loadReminder()
    const onKey = (event) => {
      if (event.key === "Escape") close()
    }
    const onVisible = () => {
      if (document.visibilityState === "visible") loadReminder()
    }
    window.addEventListener("keydown", onKey)
    document.addEventListener("visibilitychange", onVisible)
    return () => {
      window.removeEventListener("keydown", onKey)
      document.removeEventListener("visibilitychange", onVisible)
    }
  })
</script>

<!-- svelte-ignore a11y-click-events-have-key-events -->
<div class="backdrop" on:click|self={close} data-test="settings">
  <div class="dialog" role="dialog" aria-modal="true" aria-labelledby="settings-title">
    <h2 id="settings-title">Einstellungen</h2>

    <div class="option column">
      <span class="text">
        <span class="title">🎯 Tagesziel</span>
        <span class="hint">Lektionen pro Tag</span>
      </span>
      <div class="goals" role="radiogroup" aria-label="Tagesziel">
        {#each GOAL_OPTIONS as option}
          <button
            type="button"
            role="radio"
            aria-checked={option === $daily.goal}
            class:selected={option === $daily.goal}
            data-test="goal option"
            on:click={() => setGoal(option)}>{option}</button
          >
        {/each}
      </div>
    </div>

    {#if reminder}
      <div class="option column" data-test="reminder">
        <label class="row">
          <span class="text">
            <span class="title">🔔 Tägliche Erinnerung</span>
            <span class="hint">
              {#if reminder.enabled && reminder.allowed === false}
                Benachrichtigungen sind blockiert. Bitte in den
                Android-Einstellungen für Verda Stelo erlauben.
              {:else}
                Nur wenn dein Tagesziel bis dahin noch nicht erreicht ist.
              {/if}
            </span>
          </span>
          <input
            type="checkbox"
            class="switch"
            checked={reminder.enabled}
            on:change={(event) => saveReminder(event.target.checked, reminder.hour)}
          />
        </label>
        {#if reminder.enabled}
          <select
            value={reminder.hour}
            aria-label="Uhrzeit der Erinnerung"
            on:change={(event) => saveReminder(true, event.target.value)}
          >
            {#each REMINDER_HOURS as hour}
              <option value={hour}>um {hour}:00 Uhr</option>
            {/each}
          </select>
        {/if}
      </div>
    {/if}

    <div class="option column">
      <span class="text">
        <span class="title">🌓 Darstellung</span>
      </span>
      <div class="goals" role="radiogroup" aria-label="Darstellung">
        {#each THEMES as [value, label]}
          <button
            type="button"
            role="radio"
            class="wide"
            aria-checked={$prefs.theme === value}
            class:selected={$prefs.theme === value}
            data-test="theme option"
            on:click={() => setPref("theme", value)}>{label}</button
          >
        {/each}
      </div>
    </div>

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

    <div class="option column" data-test="backup">
      <span class="text">
        <span class="title">💾 Lernstand</span>
        <span class="hint">
          Er liegt nur auf diesem Gerät. Mit einer Datei kannst du ihn sichern
          oder auf ein anderes Gerät übertragen. Beim Laden kommt der Stand aus
          der Datei dazu, es geht nichts verloren.
        </span>
      </span>
      <div class="goals">
        <button
          type="button"
          class="wide"
          disabled={beschaeftigt}
          data-test="backup save"
          on:click={sichern}>Sichern</button
        >
        <button
          type="button"
          class="wide"
          disabled={beschaeftigt}
          data-test="backup load"
          on:click={() => dateiFeld.click()}>Laden</button
        >
        <input
          type="file"
          accept=".json,application/json"
          hidden
          bind:this={dateiFeld}
          data-test="backup file"
          on:change={laden}
        />
      </div>
      {#if meldung}
        <span class="hint" class:fehler role="status" data-test="backup message"
          >{meldung}</span
        >
      {/if}
    </div>

    <button type="button" class="done" on:click={close}>Fertig</button>
  </div>
</div>

<style>
  .backdrop {
    position: fixed;
    inset: 0;
    z-index: 1000;
    background: var(--vs-overlay);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }
  .dialog {
    background: var(--vs-surface);
    color: var(--vs-text);
    border-radius: 14px;
    padding: 20px 18px 16px;
    width: 100%;
    max-width: 440px;
    max-height: calc(100vh - 32px);
    overflow-y: auto;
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
    border-top: 1px solid var(--vs-surface-3);
    cursor: pointer;
  }
  .text {
    display: flex;
    flex-direction: column;
    gap: 2px;
  }
  .option.column {
    flex-direction: column;
    align-items: stretch;
    cursor: default;
  }
  .row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    cursor: pointer;
  }
  .goals {
    display: flex;
    gap: 8px;
  }
  .goals button {
    flex: 1;
    height: 40px;
    border-radius: 10px;
    border: 2px solid var(--vs-primary);
    background: var(--vs-surface);
    color: var(--vs-primary);
    font-weight: 700;
    font-size: 1rem;
    cursor: pointer;
  }
  .goals button.wide {
    font-size: 0.85rem;
    font-weight: 600;
  }
  .goals button.selected {
    background: var(--vs-primary);
    color: var(--vs-on-primary);
  }
  select {
    font: inherit;
    padding: 8px 10px;
    border-radius: 10px;
    border: 1px solid var(--vs-border);
    background: var(--vs-surface);
  }
  .title {
    font-weight: 600;
  }
  .hint {
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .hint.fehler {
    color: var(--vs-danger);
  }
  .goals button:disabled {
    opacity: 0.5;
  }
  .switch {
    appearance: none;
    -webkit-appearance: none;
    flex: none;
    width: 50px;
    height: 28px;
    border-radius: 14px;
    background: var(--vs-surface-3);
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
    background: #fff;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
    transition: transform 0.2s;
  }
  .switch:checked {
    background: var(--vs-success);
  }
  .switch:checked::after {
    transform: translateX(22px);
  }
  .switch:focus-visible {
    outline: 2px solid var(--vs-primary);
    outline-offset: 2px;
  }
  .done {
    display: block;
    width: 100%;
    margin-top: 12px;
    padding: 10px;
    border: none;
    border-radius: 10px;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
  }
</style>
