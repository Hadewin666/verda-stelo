<script lang="ts">
  // Kompakte Kursuebersicht: Module zum Auf- und Zuklappen, Lektionen als Zeilen
  import { onMount } from "svelte"
  import live from "../db/live"
  import getSkillStats from "../db/skill/getSkillStats"
  import Picture from "./Picture.svelte"
  import isBrowser from "../utils/isBrowser"
  import { quizStars } from "../quiz"

  export let modules = []
  export let courseName

  const STORAGE_KEY = "verdastelo-module-offen"
  let stats = {}
  let loaded = false
  let openState = {}

  const loadOpenState = () => {
    if (!isBrowser()) return {}
    try {
      return JSON.parse(window.localStorage.getItem(STORAGE_KEY) || "{}") || {}
    } catch {
      return {}
    }
  }

  const saveOpenState = () => {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(openState))
    } catch {
      // egal
    }
  }

  const statusOf = (skill, allStats = stats) => {
    const s = allStats[skill.id]
    if (!s || !s.started) return "new"
    if (s.progress >= skill.levels) return s.stale ? "due" : "done"
    return "started"
  }

  const practiceHref = (skill) =>
    `course/${courseName}/skill/${skill.practiceHref}`
  const introHref = (skill) => `${practiceHref(skill)}/introduction`
  const hrefFor = (skill, status) =>
    status === "new" && skill.introduction ? introHref(skill) : practiceHref(skill)

  const progressOf = (skill, allStats) => allStats[skill.id]?.progress || 0
  const level = (skill, allStats) =>
    Math.min(Math.floor(progressOf(skill, allStats)) + 1, skill.levels)
  const percent = (skill, allStats) =>
    Math.min(100, Math.round((progressOf(skill, allStats) / skill.levels) * 100))

  const finishedCount = (module, allStats) =>
    module.skills.filter((skill) => ["done", "due"].includes(statusOf(skill, allStats))).length

  const starsOf = (skill, state) => (state[skill.id] && state[skill.id].best) || 0
  const moduleStars = (module, state) =>
    module.skills.reduce((sum, skill) => sum + starsOf(skill, state), 0)

  // Standard: das Modul mit der naechsten offenen Lektion ist aufgeklappt
  const currentModuleIndex = (allStats) => {
    const index = modules.findIndex((module) =>
      module.skills.some((skill) => ["new", "started"].includes(statusOf(skill, allStats)))
    )
    return index === -1 ? 0 : index
  }

  const isOpen = (module, index, state = openState, allStats = stats, ready = loaded) =>
    module.title in state
      ? state[module.title]
      : index === (ready ? currentModuleIndex(allStats) : 0)

  const toggle = (module, index) => {
    openState = { ...openState, [module.title]: !isOpen(module, index) }
    saveOpenState()
  }

  onMount(() => {
    openState = loadOpenState()
    live((db) => {
      if (!db) return
      const skills = modules.flatMap((module) => module.skills)
      Promise.all(
        skills.map((skill) => getSkillStats(db, { id: skill.id }).catch(() => null))
      ).then((results) => {
        const next = {}
        skills.forEach((skill, i) => {
          if (results[i]) next[skill.id] = results[i]
        })
        stats = next
        loaded = true
      })
    })
  })
</script>

<div class="course-map">
  {#each modules as module, index (module.title)}
    {@const open = isOpen(module, index, openState, stats, loaded)}
    <section class="module" class:open>
      <button
        type="button"
        class="module-head"
        aria-expanded={open}
        on:click={() => toggle(module, index)}
      >
        <span class="module-title">{module.title}</span>
        {#if moduleStars(module, $quizStars) > 0}
          <span class="module-stars" title="Quiz-Sterne">★ {moduleStars(module, $quizStars)}</span>
        {/if}
        <span class="module-count"
          >{finishedCount(module, stats)}/{module.skills.length}</span
        >
        <span class="chevron" aria-hidden="true">›</span>
      </button>

      <!-- Zugeklappt nur versteckt (nicht entfernt): der statische Export
           folgt den Links und erzeugt so alle Lektionsseiten -->
      <ul class="skills" hidden={!open}>
          {#each module.skills as skill (skill.id)}
            {@const status = statusOf(skill, stats)}
            <li class={`skill ${status}`} data-test="skill row">
              <a class="skill-main" href={hrefFor(skill, status)}>
                <div class="icon">
                  <Picture src={skill.imageSet && skill.imageSet[0]} size="1.7rem" />
                  {#if status === "done"}<span class="badge done">✓</span>{/if}
                  {#if status === "due"}<span class="badge due">↻</span>{/if}
                </div>
                <div class="text">
                  <div class="title">{skill.title}</div>
                  {#if status === "new"}
                    <div class="sub">
                      Neu: {(skill.summary || []).slice(0, 3).join(", ")}{(skill.summary ||
                        []).length > 3
                        ? " …"
                        : ""}
                    </div>
                  {:else if status === "started"}
                    <div class="mini-bar" aria-hidden="true">
                      <div style={`width: ${percent(skill, stats)}%`} />
                    </div>
                    <div class="sub">Level {level(skill, stats)} von {skill.levels}</div>
                  {:else if status === "done"}
                    <div class="sub ok">Geschafft · nochmal üben</div>
                  {:else}
                    <div class="sub warn">Wiederholung fällig</div>
                  {/if}
                </div>
                <span class="go" aria-hidden="true">›</span>
              </a>
              <div class="extras">
                {#if skill.introduction}
                  <a class="pill" href={introHref(skill)} aria-label={`Erklärung zu ${skill.title}`}
                    >📖 Erklärung</a
                  >
                {/if}
                {#if skill.dialogue}
                  <a class="pill" href={`${practiceHref(skill)}/gespraech`} data-test="dialogue link"
                    >💬 Gespräch</a
                  >
                {/if}
                <a
                  class="pill quiz"
                  href={`${practiceHref(skill)}/quiz`}
                  data-test="quiz link"
                  aria-label={`Quiz zu ${skill.title}, ${starsOf(skill, $quizStars)} von 3 Sternen`}
                  >Quiz <span class="stars"
                    >{#each [1, 2, 3] as n}<span class:on={n <= starsOf(skill, $quizStars)}>★</span
                      >{/each}</span
                  ></a
                >
              </div>
            </li>
          {/each}
      </ul>
    </section>
  {/each}
</div>

<style>
  .course-map {
    max-width: 720px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .module {
    background: var(--vs-surface);
    border-radius: 14px;
    box-shadow: var(--vs-shadow);
    overflow: hidden;
  }
  .module-head {
    width: 100%;
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 14px 16px;
    border: none;
    background: none;
    font: inherit;
    text-align: left;
    cursor: pointer;
    color: var(--vs-primary);
  }
  .module-title {
    flex: 1;
    font-size: 1.15rem;
    font-weight: 700;
  }
  .module-count {
    font-size: 0.85rem;
    color: var(--vs-text-muted);
  }
  .chevron {
    font-size: 1.4rem;
    line-height: 1;
    color: var(--vs-text-muted);
    transition: transform 0.2s;
  }
  .open .chevron {
    transform: rotate(90deg);
  }
  .skills[hidden] {
    display: none;
  }
  .skills {
    list-style: none;
    margin: 0;
    padding: 0 8px 8px;
  }
  .module-stars {
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--vs-star);
  }
  .skill {
    display: flex;
    flex-direction: column;
    border-top: 1px solid var(--vs-border);
    padding-bottom: 8px;
  }
  .extras {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    padding: 0 8px 0 10px;
  }
  @media (min-width: 480px) {
    .extras {
      padding-left: 68px;
    }
  }
  .pill {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 3px 10px;
    border-radius: 99px;
    background: var(--vs-surface-2);
    color: var(--vs-text);
    font-size: 0.78rem;
    font-weight: 600;
    text-decoration: none;
    white-space: nowrap;
  }
  .pill:hover,
  .pill:active {
    background: var(--vs-primary-soft);
    color: var(--vs-text);
  }
  .pill .stars {
    letter-spacing: 1px;
    color: var(--vs-surface-3);
  }
  .pill .stars .on {
    color: var(--vs-star);
  }
  .skill-main {
    width: 100%;
    min-width: 0;
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 8px;
    color: inherit;
    text-decoration: none;
    border-radius: 10px;
  }
  .skill-main:active,
  .skill-main:hover {
    background: var(--vs-surface-2);
    color: inherit;
  }
  .icon {
    position: relative;
    flex: none;
    width: 48px;
  }
  .badge {
    position: absolute;
    right: -4px;
    bottom: -4px;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    color: var(--vs-on-primary);
    font-size: 0.7rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 2px solid var(--vs-surface);
  }
  .badge.done {
    background: var(--vs-success);
  }
  .badge.due {
    background: var(--vs-warning);
  }
  .text {
    flex: 1;
    min-width: 0;
  }
  .title {
    font-weight: 650;
    color: var(--vs-text);
    line-height: 1.25;
  }
  .sub {
    font-size: 0.8rem;
    color: var(--vs-text-muted);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .sub.ok {
    color: var(--vs-success);
  }
  .sub.warn {
    color: var(--vs-warning);
    font-weight: 600;
  }
  .mini-bar {
    height: 6px;
    border-radius: 3px;
    background: var(--vs-surface-3);
    overflow: hidden;
    margin: 4px 0 2px;
    max-width: 180px;
  }
  .mini-bar div {
    height: 100%;
    background: var(--vs-primary);
    border-radius: 3px;
  }
  .go {
    flex: none;
    font-size: 1.4rem;
    color: var(--vs-text-muted);
  }
  .done .title {
    color: var(--vs-text-muted);
  }
</style>
