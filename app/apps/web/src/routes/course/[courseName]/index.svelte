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
