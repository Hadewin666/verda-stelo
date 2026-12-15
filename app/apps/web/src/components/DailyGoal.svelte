<script lang="ts">
  import { onMount } from "svelte"
  import live from "../db/live"
  import getSkillStats from "../db/skill/getSkillStats"
  import { daily, getStreak, getToday, getWeek } from "../daily"

  export let modules = []
  export let courseName

  let task = null

  $: streak = getStreak($daily)
  $: today = getToday($daily)
  $: goal = $daily.goal
  $: done = today >= goal
  $: week = getWeek($daily)
  $: percent = Math.min(100, Math.round((today / goal) * 100))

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
    background: white;
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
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
    color: #e8590c;
  }
  .today {
    flex: 1;
  }
  .today-label {
    font-weight: 600;
    margin-bottom: 5px;
    font-size: 0.95rem;
  }
  .bar {
    height: 10px;
    border-radius: 5px;
    background: #ece7df;
    overflow: hidden;
  }
  .bar-fill {
    height: 100%;
    background: #3d9970;
    border-radius: 7px;
    transition: width 0.4s ease;
  }
  .bar-fill.done {
    background: linear-gradient(90deg, #3d9970, #2ecc71);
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
    background: #ece7df;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 700;
    color: #666;
  }
  .day.partial .dot {
    background: #ffe8cc;
    color: #b35c00;
  }
  .day.reached .dot {
    background: #3d9970;
    color: white;
  }
  .day.today .dot {
    box-shadow: 0 0 0 2px #325f74;
  }
  .day-label {
    font-size: 0.75rem;
    color: #666;
  }
  .task {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    border-radius: 12px;
    padding: 10px 14px;
    background: #325f74;
    color: white;
    text-decoration: none;
  }
  .task:hover {
    filter: brightness(1.08);
    color: white;
  }
  .task-review {
    background: #c0392b;
  }
  .task-new {
    background: #3d9970;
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
