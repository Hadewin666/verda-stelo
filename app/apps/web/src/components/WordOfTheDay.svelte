<script lang="ts">
  // Wenn man auf der Startseite eine Weile nichts tippt, stellt Vulpo das
  // Wort des Tages vor (hoechstens einmal am Tag).
  import { onMount } from "svelte"
  import { fly, fade } from "svelte/transition"
  import Vulpo from "./Vulpo.svelte"
  import Picture from "./Picture.svelte"
  import { get_word_list } from "../course-client"
  import { wordOfTheDay, dayNumber } from "../vulpo"
  import { speak } from "../media/sound"
  import isBrowser from "../utils/isBrowser"
  import { wotdRequest } from "../wotd"

  export let courseName
  export let idleSeconds = 20

  const SEEN_KEY = "verdastelo-wort-des-tages"
  let word = null
  let open = false
  let timer = null

  const seenToday = () => {
    try {
      return window.localStorage.getItem(SEEN_KEY) === String(dayNumber())
    } catch {
      return false
    }
  }

  const markSeen = () => {
    try {
      window.localStorage.setItem(SEEN_KEY, String(dayNumber()))
    } catch {
      // egal
    }
  }

  const close = () => {
    open = false
    markSeen()
  }

  const restart = () => {
    clearTimeout(timer)
    if (open || seenToday() || !word) return
    timer = setTimeout(() => {
      if (document.querySelector("[data-test=settings]")) return restart()
      open = true
      markSeen()
    }, idleSeconds * 1000)
  }

  onMount(() => {
    if (!isBrowser()) return
    word = wordOfTheDay(get_word_list(courseName))
    // Tipp auf den Stern/Schriftzug oben links: jederzeit wieder zeigen
    let first = true
    const unsubscribe = wotdRequest.subscribe(() => {
      if (first) {
        first = false
        return
      }
      if (!word) return
      clearTimeout(timer)
      open = true
      markSeen()
    })
    const events = ["pointerdown", "keydown", "scroll", "touchstart"]
    events.forEach((name) => window.addEventListener(name, restart, { passive: true }))
    restart()
    return () => {
      unsubscribe()
      clearTimeout(timer)
      events.forEach((name) => window.removeEventListener(name, restart))
    }
  })
</script>

{#if open && word}
  <!-- svelte-ignore a11y-click-events-have-key-events -->
  <div class="backdrop" role="presentation" transition:fade={{ duration: 200 }} on:click={close} />
  <aside
    class="wotd"
    role="dialog"
    aria-label="Wort des Tages"
    data-test="word of the day"
    transition:fly={{ y: 80, duration: 350 }}
  >
    <div class="vulpo"><Vulpo pose="zeigen" size="6.5rem" /></div>
    <div class="bubble">
      <div class="kicker">Vorto de la tago · Wort des Tages</div>
      <div class="word">
        <div class="pic"><Picture src={word.picture} size="2.2rem" /></div>
        <div>
          <div class="eo">{word.eo}</div>
          <div class="de">{word.de}</div>
        </div>
      </div>
      <div class="from">aus der Lektion „{word.skill}“</div>
      <div class="buttons">
        {#if word.audio}
          <button type="button" class="listen" on:click={() => speak(word.audio)}>🔊 Anhören</button>
        {/if}
        <button type="button" class="ok" on:click={close}>Dankon!</button>
      </div>
    </div>
  </aside>
{/if}

<style>
  .backdrop {
    position: fixed;
    inset: 0;
    z-index: 900;
    background: var(--vs-overlay);
  }
  .wotd {
    position: fixed;
    z-index: 901;
    left: 12px;
    right: 12px;
    bottom: 16px;
    max-width: 460px;
    margin: 0 auto;
    display: flex;
    align-items: flex-end;
    gap: 4px;
  }
  .vulpo {
    flex: none;
    margin-bottom: -6px;
  }
  .bubble {
    position: relative;
    flex: 1;
    background: var(--vs-surface);
    color: var(--vs-text);
    border-radius: 18px;
    padding: 14px 16px;
    box-shadow: var(--vs-shadow), 0 8px 30px rgba(0, 0, 0, 0.25);
    margin-bottom: 40px;
  }
  .bubble::before {
    content: "";
    position: absolute;
    left: -9px;
    bottom: 22px;
    border-width: 9px 10px 9px 0;
    border-style: solid;
    border-color: transparent var(--vs-surface) transparent transparent;
  }
  .kicker {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--vs-primary-strong);
  }
  .word {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 8px 0 4px;
  }
  .pic {
    width: 3.4rem;
    flex: none;
  }
  .eo {
    font-size: 1.6rem;
    font-weight: 800;
    line-height: 1.1;
  }
  .de {
    color: var(--vs-text-muted);
  }
  .from {
    font-size: 0.8rem;
    color: var(--vs-text-muted);
  }
  .buttons {
    display: flex;
    gap: 8px;
    margin-top: 10px;
  }
  .buttons button {
    flex: 1;
    font: inherit;
    font-weight: 600;
    padding: 9px 10px;
    border-radius: 10px;
    cursor: pointer;
  }
  .listen {
    background: var(--vs-surface);
    color: var(--vs-primary-strong);
    border: 2px solid var(--vs-primary);
  }
  .ok {
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    border: 2px solid var(--vs-primary);
  }
</style>
