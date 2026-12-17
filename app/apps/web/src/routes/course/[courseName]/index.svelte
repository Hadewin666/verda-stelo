<script lang="ts" context="module">
  export async function preload(page) {
    const { get_course } = await import("../../../course-client")
    const { courseName } = page.params

    return await get_course({ courseName })
  }
</script>

<script lang="ts">
  import { locale } from "svelte-i18n"
  import DailyGoal from "../../../components/DailyGoal.svelte"
  import CourseMap from "../../../components/CourseMap.svelte"
  import WordOfTheDay from "../../../components/WordOfTheDay.svelte"
  import NavBar from "../../../components/NavBar.svelte"
  import type { ModulesType } from "../../../types/ModulesType"

  export let courseName = null
  export let modules: ModulesType = null
  export let languageName = null
  export let repositoryURL = null
  export let uiLanguage = "es"

  locale.set(uiLanguage)
</script>

<svelte:head>
  <title>Verda Stelo – {languageName} lernen</title>
</svelte:head>

<NavBar />

<main class="start">
  <DailyGoal {modules} {courseName} />
  <nav class="tiles" aria-label="Mehr üben">
    <a class="tile" href={`course/${courseName}/spiele`} data-test="tile games">
      <span class="tile-icon">🎮</span><span>Spiele</span>
    </a>
    <a class="tile" href={`course/${courseName}/woerterbuch`} data-test="tile dictionary">
      <span class="tile-icon">📖</span><span>Wörterbuch</span>
    </a>
    <a class="tile" href={`course/${courseName}/statistik`} data-test="tile stats">
      <span class="tile-icon">📊</span><span>Statistik</span>
    </a>
  </nav>
  <h2 class="kurs-titel">Dein Kurs</h2>
  <CourseMap {modules} {courseName} />
  <WordOfTheDay {courseName} />

  <footer class="fuss">
    <strong>Verda Stelo</strong> · Esperanto für Deutschsprachige ·
    <a href="https://github.com/Hadewin666/verda-stelo">Quellcode</a>
    (AGPL-3.0) · Kurs: CC BY-SA 4.0 · basiert auf
    <a href="https://github.com/kantord/LibreLingo">LibreLingo</a>
    von Dániel Kántor und Mitwirkenden.
  </footer>
</main>

<style type="text/scss">
  .start {
    max-width: 760px;
    margin: 0 auto;
    padding: 14px 14px 24px;
  }
  .tiles {
    max-width: 720px;
    margin: 12px auto 0;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
  .tile {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
    padding: 10px 6px;
    border-radius: 14px;
    background: var(--vs-surface);
    box-shadow: var(--vs-shadow);
    color: var(--vs-text);
    font-weight: 700;
    font-size: 0.9rem;
    text-decoration: none;
  }
  .tile:hover,
  .tile:active {
    background: var(--vs-primary-soft);
    color: var(--vs-text);
  }
  .tile-icon {
    font-size: 1.6rem;
    line-height: 1.2;
  }
  .kurs-titel {
    max-width: 720px;
    margin: 20px auto 8px;
    padding: 0 4px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--vs-text-muted);
  }
  .fuss a {
    color: var(--vs-primary);
  }
  .fuss {
    max-width: 720px;
    margin: 28px auto 0;
    font-size: 0.75rem;
    color: var(--vs-text-muted);
    text-align: center;
    line-height: 1.5;
  }
</style>
