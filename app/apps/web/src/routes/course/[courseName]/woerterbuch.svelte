<script lang="ts" context="module">
  export async function preload(page) {
    const { courseName } = page.params
    return { courseName }
  }
</script>

<script lang="ts">
  // Woerterbuch: fuellt sich Lektion fuer Lektion mit allem, was man angefangen hat
  import { onMount } from "svelte"
  import NavBar from "../../../components/NavBar.svelte"
  import Picture from "../../../components/Picture.svelte"
  import Vulpo from "../../../components/Vulpo.svelte"
  import { get_wordlist } from "../../../course-client"
  import { loadSkillStats, startedIds } from "../../../utils/progress"
  import { speak } from "../../../media/sound"
  import { alivoWoerter, schluessel } from "../../../alivo"
  import { prefs } from "../../../prefs"

  export let courseName

  const lessons = get_wordlist(courseName)
  let unlocked = new Set()
  let loaded = false
  let query = ""
  let showPhrases = false

  // x-System und Hutzeichen gleich behandeln: "cx" findet "ĉ"
  const X = { ĉ: "cx", ĝ: "gx", ĥ: "hx", ĵ: "jx", ŝ: "sx", ŭ: "ux" }
  const norm = (text) =>
    (text || "")
      .toLowerCase()
      .replace(/[ĉĝĥĵŝŭ]/g, (c) => X[c])
      .replace(/[^a-z0-9äöüß ]/g, "")

  onMount(async () => {
    unlocked = startedIds(await loadSkillStats(lessons.map((lesson) => lesson.id)))
    loaded = true
  })

  // Woerter aus der App Alivo, deren Lektion hier noch nicht angefangen ist
  const kurswoerter = new Map(
    lessons.flatMap((lesson) =>
      lesson.words.map((word) => [schluessel(word.eo), { word, id: lesson.id }])
    )
  )
  $: ausAlivo = Object.entries($alivoWoerter)
    .filter(([key]) => !(kurswoerter.has(key) && unlocked.has(kurswoerter.get(key).id)))
    .map(([key, wort]) => (kurswoerter.has(key) ? kurswoerter.get(key).word : wort))
    .sort((a, b) => a.eo.localeCompare(b.eo, "eo"))

  $: open = lessons.filter((lesson) => unlocked.has(lesson.id))
  $: locked = lessons.filter((lesson) => !unlocked.has(lesson.id))
  $: totalWords = lessons.reduce((n, lesson) => n + lesson.words.length, 0)
  $: openWords = open.reduce((n, lesson) => n + lesson.words.length, 0)
  $: q = norm(query.trim())
  $: matches = (entry) =>
    !q ||
    norm(entry.eo).includes(q) ||
    norm(entry.de).includes(q) ||
    (entry.alsoDe || []).some((de) => norm(de).includes(q))
  $: results = open
    .map((lesson) => ({
      lesson,
      entries: (showPhrases ? lesson.phrases : lesson.words).filter(matches),
    }))
    .concat(
      showPhrases
        ? []
        : { lesson: { id: "alivo", title: "Aus Alivo" }, entries: ausAlivo.filter(matches) }
    )
    .filter(({ entries }) => entries.length)
</script>

<svelte:head>
  <title>Wörterbuch – Verda Stelo</title>
</svelte:head>

<NavBar />

<main class="page">
  <header class="head">
    <Vulpo pose="lesen" size="4rem" />
    <div>
      <h1>Wörterbuch</h1>
      {#if loaded}
        <p class="sub" data-test="dictionary count">
          {openWords} von {totalWords} Wörtern freigeschaltet{#if ausAlivo.length}, {ausAlivo.length} aus Alivo{/if}
        </p>
      {/if}
    </div>
  </header>

  <div class="search">
    <input
      type="search"
      placeholder="Suchen (Esperanto oder Deutsch)"
      bind:value={query}
      data-test="dictionary search"
      autocomplete="off"
      autocapitalize="off"
      spellcheck="false"
    />
  </div>
  <div class="tabs" role="tablist">
    <button type="button" role="tab" aria-selected={!showPhrases} on:click={() => (showPhrases = false)}
      >Wörter</button
    >
    <button type="button" role="tab" aria-selected={showPhrases} on:click={() => (showPhrases = true)}
      >Sätze</button
    >
  </div>

  {#if loaded && open.length === 0 && ausAlivo.length === 0}
    <div class="empty">
      <p>Noch leer! Jede Lektion, die du anfängst, füllt dein Wörterbuch.</p>
      <a class="button-like" href={`course/${courseName}`}>Zur ersten Lektion</a>
    </div>
  {:else if loaded && results.length === 0 && q}
    <p class="empty">Nichts gefunden für „{query}“.</p>
  {/if}

  {#each results as { lesson, entries } (lesson.id)}
    <section class="lesson">
      <h2>{lesson.title}</h2>
      <ul>
        {#each entries as entry}
          <li class="entry" data-test="dictionary entry">
            {#if !showPhrases}
              <div class="pic"><Picture src={entry.picture || "·"} size="1.4rem" /></div>
            {/if}
            <div class="words">
              <div class="eo">{entry.eo}</div>
              <div class="de">
                {entry.de}{#if entry.alsoDe && entry.alsoDe.length}<span class="also"
                    >, {entry.alsoDe.join(", ")}</span
                  >{/if}
              </div>
            </div>
            {#if entry.audio && $prefs.sound}
              <button type="button" class="play" aria-label={`${entry.eo} anhören`} on:click={() => speak(entry.audio)}
                >🔊</button
              >
            {/if}
          </li>
        {/each}
      </ul>
    </section>
  {/each}

  {#if loaded && locked.length && !q}
    <section class="locked">
      <h2>Noch gesperrt</h2>
      <p>
        {locked.map((lesson) => lesson.title).join(" · ")}
      </p>
      <p class="sub">Fang eine dieser Lektionen an, dann stehen ihre Wörter hier.</p>
    </section>
  {/if}
</main>

<style>
  .page {
    max-width: 680px;
    margin: 0 auto;
    padding: 14px 14px 40px;
  }
  .head {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  h1 {
    font-size: 1.7rem;
    font-weight: 800;
    color: var(--vs-primary);
    margin: 0;
  }
  .sub {
    margin: 0;
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .search input {
    width: 100%;
    margin-top: 12px;
    padding: 10px 14px;
    font: inherit;
    font-size: 1.05rem;
    border-radius: 12px;
    border: 2px solid var(--vs-border);
    background: var(--vs-surface);
    color: var(--vs-text);
  }
  .search input:focus {
    outline: none;
    border-color: var(--vs-primary);
  }
  .tabs {
    display: flex;
    gap: 6px;
    margin: 10px 0 4px;
  }
  .tabs button {
    font: inherit;
    font-weight: 700;
    font-size: 0.9rem;
    padding: 5px 14px;
    border-radius: 99px;
    border: 2px solid var(--vs-border);
    background: var(--vs-surface);
    color: var(--vs-text-muted);
    cursor: pointer;
  }
  .tabs button[aria-selected="true"] {
    border-color: var(--vs-primary);
    background: var(--vs-primary);
    color: var(--vs-on-primary);
  }
  .lesson h2,
  .locked h2 {
    margin: 18px 4px 6px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--vs-text-muted);
  }
  ul {
    list-style: none;
    margin: 0;
    padding: 0;
    background: var(--vs-surface);
    border-radius: 14px;
    box-shadow: var(--vs-shadow);
    overflow: hidden;
  }
  .entry {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 12px;
    border-top: 1px solid var(--vs-border);
  }
  .entry:first-child {
    border-top: none;
  }
  .pic {
    flex: none;
    width: 38px;
  }
  .words {
    flex: 1;
    min-width: 0;
  }
  .eo {
    font-weight: 700;
    color: var(--vs-text);
  }
  .de {
    font-size: 0.9rem;
    color: var(--vs-text-muted);
  }
  .also {
    opacity: 0.8;
  }
  .play {
    flex: none;
    border: none;
    background: none;
    font-size: 1.15rem;
    cursor: pointer;
    padding: 4px;
  }
  .empty {
    margin-top: 20px;
    text-align: center;
    color: var(--vs-text-muted);
  }
  .locked p {
    margin: 0 4px;
    color: var(--vs-text-muted);
    font-size: 0.9rem;
  }
  .button-like {
    display: inline-block;
    padding: 9px 16px;
    border-radius: 12px;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    font-weight: 700;
    text-decoration: none;
  }
</style>
