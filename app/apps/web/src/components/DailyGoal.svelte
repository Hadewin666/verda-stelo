<script lang="ts">
  import { onMount } from "svelte"
  import live from "../db/live"
  import getSkillStats from "../db/skill/getSkillStats"
  import { daily, getStreak, getToday, getWeek } from "../daily"
  import Vulpo from "./Vulpo.svelte"

  export let modules = []
  export let courseName

  let task = null

  $: streak = getStreak($daily)
  $: today = getToday($daily)
  $: goal = $daily.goal
  $: done = today >= goal
  $: week = getWeek($daily)
  $: percent = Math.min(100, Math.round((today / goal) * 100))
  // Vulpo schlaeft, bis heute geuebt wurde, und jubelt beim erreichten Ziel
  $: vulpoPose = done ? "jubeln" : today > 0 ? "daumen" : "schlafen"

  const allSkills = () =>
    modules.flatMap(({ title: moduleTitle, skills }) =>
      skills.map((skill) => ({ ...skill, moduleTitle }))
    )

  const hrefFor = (skill, started) => {
    const practice = `course/${courseName}/skill/${skill.practiceHref}`
    return !started && skill.introduction ? `${practice}/introduction` : practice
  }

  // Tagesaufgabe: zuerst faellige Wiederholungen, dann angefangene, dann neue Lektionen
  const pickTask = async (db) => {
    const skills = allSkills()
    const stats = await Promise.all(
      skills.map((skill) =>
        getSkillStats(db, { id: skill.id }).catch(() => null)
      )
    )
    const enriched = skills.map((skill, i) => {
      const s = stats[i] || { started: false, stale: null, progress: 0 }
      const completed = s.progress >= skill.levels
      return { skill, ...s, completed, due: completed && s.stale }
    })
    const due = enriched.find((x) => x.due)
    if (due) {
      return {
        kind: "review",
        label: "Wiederholen",
        hint: "Diese Lektion ist zur Wiederholung fällig.",
        title: due.skill.title,
        href: hrefFor(due.skill, true),
      }
    }
    const inProgress = enriched.find((x) => x.started && !x.completed)
    if (inProgress) {
      return {
        kind: "continue",
        label: "Weiterlernen",
        hint: `Level ${Math.min(
          Math.floor(inProgress.progress) + 1,
          inProgress.skill.levels
        )} von ${inProgress.skill.levels}`,
        title: inProgress.skill.title,
        href: hrefFor(inProgress.skill, true),
      }
    }
    const next = enriched.find((x) => !x.started)
    if (next) {
      return {
        kind: "new",
        label: "Neue Lektion",
        hint: next.skill.moduleTitle,
        title: next.skill.title,
        href: hrefFor(next.skill, false),
      }
    }
    const any = enriched[Math.floor(Math.random() * enriched.length)]
    return any
      ? {
          kind: "review",
          label: "Freies Üben",
          hint: "Alles geschafft! Wiederhole, was du magst.",
          title: any.skill.title,
          href: hrefFor(any.skill, true),
        }
      : null
  }

  onMount(() => {
    live((db) => {
      if (!db) return
      pickTask(db)
        .then((result) => {
          task = result
        })
        .catch(() => {})
    })
  })
</script>

<section class="daily" data-test="daily goal">
  <div class="top">
    <div
      class="streak"
      class:active={streak > 0}
      title="Tage in Folge mit erreichtem Tagesziel"
    >
      <span class="flame">🔥</span>
      <span class="streak-number">{streak}</span>
    </div>
    <div class="today">
      <div class="today-label">
        {#if done}
          Tagesziel erreicht! 🎉
        {:else}
          Heute {today} von {goal}
          {goal === 1 ? "Lektion" : "Lektionen"}
        {/if}
      </div>
      <div class="bar" aria-hidden="true">
        <div class="bar-fill" class:done style={`width: ${percent}%`} />
      </div>
    </div>
    <div class="vulpo-corner" title="Vulpo">
      <Vulpo pose={vulpoPose} size="3.4rem" />
    </div>
  </div>

  <div class="week" aria-label="Letzte 7 Tage">
    {#each week as day}
      <div
        class="day"
        class:reached={day.reached}
        class:partial={!day.reached && day.count > 0}
        class:today={day.isToday}
      >
        <div class="dot">
          {day.reached ? "✓" : day.count > 0 ? day.count : ""}
        </div>
        <div class="day-label">{day.label}</div>
      </div>
    {/each}
  </div>

  {#if task}
    <a class={`task task-${task.kind}`} href={task.href} data-test="daily task">
      <div class="task-text">
        <div class="task-kicker">{task.label}</div>
        <div class="task-title">{task.title}</div>
        <div class="task-hint">{task.hint}</div>
      </div>
      <div class="task-go">Los ›</div>
    </a>
  {/if}
</section>

<style>
  .daily {
    background: var(--vs-surface);
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: var(--vs-shadow);
    max-width: 720px;
    margin: 0 auto;
  }
  .top {
    display: flex;
    align-items: center;
    gap: 14px;
  }
  .streak {
    display: flex;
    align-items: center;
    gap: 2px;
    filter: grayscale(1);
    opacity: 0.55;
  }
  .streak.active {
    filter: none;
    opacity: 1;
  }
  .flame {
    font-size: 1.7rem;
    line-height: 1;
  }
  .streak-number {
    font-size: 1.5rem;
    font-weight: 700;
    line-height: 1.1;
    color: var(--vs-accent);
  }
  .today {
    flex: 1;
    min-width: 0;
  }
  .vulpo-corner {
    flex: none;
    margin: -6px -4px -6px 0;
  }
  .today-label {
    font-weight: 600;
    margin-bottom: 5px;
    font-size: 0.95rem;
  }
  .bar {
    height: 10px;
    border-radius: 5px;
    background: var(--vs-surface-3);
    overflow: hidden;
  }
  .bar-fill {
    height: 100%;
    background: var(--vs-success);
    border-radius: 7px;
    transition: width 0.4s ease;
  }
  .bar-fill.done {
    background: linear-gradient(90deg, var(--vs-success), var(--vs-primary-strong));
  }
  .week {
    display: flex;
    justify-content: space-between;
    margin: 12px 0 10px;
  }
  .day {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    flex: 1;
  }
  .dot {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    background: var(--vs-surface-3);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--vs-text-muted);
  }
  .day.partial .dot {
    background: var(--vs-accent-soft);
    color: var(--vs-accent);
  }
  .day.reached .dot {
    background: var(--vs-success);
    color: var(--vs-on-primary);
  }
  .day.today .dot {
    box-shadow: 0 0 0 2px var(--vs-primary);
  }
  .day-label {
    font-size: 0.75rem;
    color: var(--vs-text-muted);
  }
  .task {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    border-radius: 12px;
    padding: 10px 14px;
    background: var(--vs-primary);
    color: var(--vs-on-primary);
    text-decoration: none;
  }
  .task:hover {
    filter: brightness(1.08);
    color: var(--vs-on-primary);
  }
  .task-review {
    background: var(--vs-danger);
  }
  .task-new {
    background: var(--vs-success);
  }
  .task-kicker {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    opacity: 0.9;
  }
  .task-title {
    font-size: 1.15rem;
    font-weight: 700;
  }
  .task-hint {
    font-size: 0.85rem;
    opacity: 0.9;
  }
  .task-go {
    font-weight: 700;
    font-size: 1.1rem;
    white-space: nowrap;
  }
</style>
