<script lang="ts" context="module">
  export async function preload(page) {
    const { get_course } = await import("../../../course-client")
    const { courseName } = page.params
    return await get_course({ courseName })
  }
</script>

<script lang="ts">
  // Lernstatistik
  import { onMount } from "svelte"
  import NavBar from "../../../components/NavBar.svelte"
  import Vulpo from "../../../components/Vulpo.svelte"
  import { get_wordlist } from "../../../course-client"
  import { loadSkillStats, startedIds, loadPractices } from "../../../utils/progress"
  import { daily, dayKey, getStreak, getBestStreak } from "../../../daily"
  import { learnStats, hardestItems } from "../../../learnStats"
  import { quizStars, totalStars } from "../../../quiz"
  import { gameRecords } from "../../../games"

  export let courseName
  export let modules = []

  const lessons = get_wordlist(courseName)
  let skillStats = {}
  let practices = []
  let loaded = false

  onMount(async () => {
    skillStats = await loadSkillStats(lessons.map((lesson) => lesson.id))
    practices = await loadPractices()
    loaded = true
  })

  const DAYS = 14
  const NAMES = ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"]
  const lastDays = (state) => {
    const result = []
    for (let i = DAYS - 1; i >= 0; i -= 1) {
      const date = new Date()
      date.setDate(date.getDate() - i)
      const key = dayKey(date)
      result.push({ key, label: i === 0 ? "heute" : NAMES[date.getDay()], count: state.days[key] || 0 })
    }
    return result
  }

  $: skills = modules.flatMap((module) => module.skills)
  $: started = startedIds(skillStats)
  $: wordsTotal = lessons.reduce((n, l) => n + l.words.length, 0)
  $: wordsLearned = lessons
    .filter((l) => started.has(l.id))
    .reduce((n, l) => n + l.words.length, 0)
  $: finished = skills.filter(
    (skill) => skillStats[skill.id] && skillStats[skill.id].progress >= skill.levels
  ).length
  $: practiceDays = Object.values($daily.days).filter((n) => n > 0).length
  $: lessonsDone = practices.filter(({ correct }) => correct === undefined || correct > 0).length
  $: accuracy = $learnStats.answers ? Math.round((100 * $learnStats.right) / $learnStats.answers) : null
  $: stars = totalStars($quizStars)
  $: maxStars = skills.length * 3
  $: days = lastDays($daily)
  $: maxDay = Math.max(1, ...days.map((d) => d.count))
  $: hardest = hardestItems($learnStats, 6)
  $: streak = getStreak($daily)
  $: best = getBestStreak($daily)

  const GAME_NAMES = {
    galgen: ["Galgenmännchen", "Wörter am Stück"],
    wortsalat: ["Wortsalat", "Punkte"],
    memory: ["Memory", "Züge (weniger ist besser)"],
    rennen: ["60-Sekunden-Rennen", "Punkte"],
  }
</script>

<svelte:head>
  <title>Statistik – Verda Stelo</title>
</svelte:head>

<NavBar />

<main class="page">
  <header class="head">
    <Vulpo pose="stolz" size="4.4rem" />
    <div>
      <h1>Deine Statistik</h1>
      <p class="sub">Alles bleibt auf deinem Gerät.</p>
    </div>
  </header>

  <div class="grid" data-test="stats grid">
    <div class="tile">
      <div class="big">🔥 {streak}</div>
      <div class="label">Tage in Folge · Rekord {best}</div>
    </div>
    <div class="tile">
      <div class="big">📅 {practiceDays}</div>
      <div class="label">Übungstage</div>
    </div>
    <div class="tile">
      <div class="big">📚 {loaded ? lessonsDone : "…"}</div>
      <div class="label">Lektionen und Quiz geübt</div>
    </div>
    <div class="tile">
      <div class="big">🎯 {accuracy === null ? "–" : `${accuracy} %`}</div>
      <div class="label">richtige Antworten ({$learnStats.answers} insgesamt)</div>
    </div>
    <div class="tile">
      <div class="big">🧠 {loaded ? wordsLearned : "…"}</div>
      <div class="label">von {wordsTotal} Wörtern kennengelernt</div>
    </div>
    <div class="tile">
      <div class="big">✅ {loaded ? finished : "…"}</div>
      <div class="label">von {skills.length} Lektionen abgeschlossen</div>
    </div>
    <div class="tile wide">
      <div class="big star">★ {stars} <span class="of">/ {maxStars}</span></div>
      <div class="label">Quiz-Sterne. Hol dir in jedem Quiz drei Sterne!</div>
      <div class="bar"><div style={`width: ${Math.round((100 * stars) / Math.max(1, maxStars))}%`} /></div>
    </div>
  </div>

  <section>
    <h2>Lektionen der letzten {DAYS} Tage</h2>
    <div class="chart" role="img" aria-label="Lektionen pro Tag in den letzten 14 Tagen">
      {#each days as day}
        <div class="col" title={`${day.key}: ${day.count}`}>
          <div class="count">{day.count || ""}</div>
          <div class="column" class:goal={day.count >= $daily.goal} style={`height: ${(day.count / maxDay) * 100}%`} />
          <div class="day">{day.label}</div>
        </div>
      {/each}
    </div>
    <p class="legend"><span class="dot goal" /> Tagesziel erreicht ({$daily.goal} {$daily.goal === 1 ? "Lektion" : "Lektionen"})</p>
  </section>

  <section>
    <h2>Das übst du am besten noch mal</h2>
    {#if hardest.length}
      <ul class="list" data-test="hardest words">
        {#each hardest as item}
          <li>
            <div class="words">
              <div class="eo">{item.eo}</div>
              <div class="de">{item.de}</div>
            </div>
            <div class="score">
              <span class="right">✓ {item.right}</span>
              <span class="wrong">✗ {item.wrong}</span>
            </div>
          </li>
        {/each}
      </ul>
    {:else}
      <p class="muted">Noch keine Fehler gesammelt. Weiter so!</p>
    {/if}
  </section>

  <section>
    <h2>Spiele-Rekorde</h2>
    <ul class="list">
      {#each Object.entries(GAME_NAMES) as [key, [name, unit]]}
        <li>
          <div class="words">
            <div class="eo">{name}</div>
            <div class="de">{unit}</div>
          </div>
          <div class="record">{$gameRecords[key] && $gameRecords[key].best !== null ? $gameRecords[key].best : "–"}</div>
        </li>
      {/each}
    </ul>
    <p class="more"><a href={`course/${courseName}/spiele`}>🎮 Zu den Spielen</a></p>
  </section>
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
  .sub,
  .muted {
    margin: 0;
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 14px;
  }
  .tile {
    background: var(--vs-surface);
    border-radius: 14px;
    box-shadow: var(--vs-shadow);
    padding: 12px 14px;
  }
  .tile.wide {
    grid-column: 1 / -1;
  }
  .big {
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--vs-text);
    line-height: 1.2;
  }
  .big.star {
    color: var(--vs-star);
  }
  .of {
    font-size: 1rem;
    color: var(--vs-text-muted);
  }
  .label {
    font-size: 0.8rem;
    color: var(--vs-text-muted);
  }
  .bar {
    height: 8px;
    border-radius: 4px;
    background: var(--vs-surface-3);
    margin-top: 8px;
    overflow: hidden;
  }
  .bar div {
    height: 100%;
    background: var(--vs-star);
  }
  h2 {
    margin: 22px 4px 8px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--vs-text-muted);
  }
  .chart {
    display: flex;
    align-items: stretch;
    gap: 4px;
    height: 150px;
    padding: 10px 10px 6px;
    background: var(--vs-surface);
    border-radius: 14px;
    box-shadow: var(--vs-shadow);
  }
  .col {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: center;
    min-width: 0;
  }
  .count {
    font-size: 0.7rem;
    color: var(--vs-text-muted);
    height: 1em;
    line-height: 1;
  }
  .column {
    width: 100%;
    max-width: 22px;
    min-height: 2px;
    border-radius: 4px 4px 0 0;
    background: var(--vs-primary-soft);
    margin-top: 2px;
  }
  .column.goal {
    background: var(--vs-primary);
  }
  .day {
    font-size: 0.62rem;
    color: var(--vs-text-muted);
    margin-top: 4px;
    white-space: nowrap;
  }
  .legend {
    font-size: 0.75rem;
    color: var(--vs-text-muted);
    margin: 6px 4px 0;
  }
  .dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 3px;
    background: var(--vs-primary);
    vertical-align: middle;
  }
  .list {
    list-style: none;
    margin: 0;
    padding: 0;
    background: var(--vs-surface);
    border-radius: 14px;
    box-shadow: var(--vs-shadow);
    overflow: hidden;
  }
  .list li {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 9px 14px;
    border-top: 1px solid var(--vs-border);
  }
  .list li:first-child {
    border-top: none;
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
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .score {
    display: flex;
    gap: 8px;
    font-weight: 700;
    font-size: 0.9rem;
  }
  .right {
    color: var(--vs-success);
  }
  .wrong {
    color: var(--vs-danger);
  }
  .record {
    font-size: 1.2rem;
    font-weight: 800;
    color: var(--vs-primary);
  }
  .more a {
    color: var(--vs-primary);
    font-weight: 700;
  }
  .more {
    margin: 8px 4px;
  }
</style>
