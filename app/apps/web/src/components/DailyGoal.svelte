<script lang="ts">
  import { onMount } from "svelte"
  import live from "../db/live"
  import getSkillStats from "../db/skill/getSkillStats"
  import {
    daily,
    getStreak,
    getToday,
    getWeek,
    getBestStreak,
    setGoal,
    GOAL_OPTIONS,
  } from "../daily"

  export let modules = []
  export let courseName

  let task = null
  let showGoalPicker = false

  // Nur in der Android-App vorhanden: Bruecke zur taeglichen Erinnerung
  let bridge = null
  let reminder = null
  const REMINDER_HOURS = Array.from({ length: 17 }, (_, i) => i + 6)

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

  $: streak = getStreak($daily)
  $: today = getToday($daily)
  $: goal = $daily.goal
  $: done = today >= goal
  $: week = getWeek($daily)
  $: best = getBestStreak($daily)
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
    bridge = window.VerdaStelo || null
    if (bridge) {
      loadReminder()
      document.addEventListener("visibilitychange", () => {
        if (document.visibilityState === "visible") loadReminder()
      })
    }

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
    <div class="streak" class:active={streak > 0} title="Tage in Folge mit erreichtem Tagesziel">
      <span class="flame">🔥</span>
      <span class="streak-number">{streak}</span>
      <span class="streak-label">{streak === 1 ? "Tag" : "Tage"}</span>
    </div>
    <div class="today">
      <div class="today-label">
        {#if done}
          Tagesziel erreicht! 🎉
        {:else}
          Heute: {today} von {goal}
          {goal === 1 ? "Lektion" : "Lektionen"}
        {/if}
      </div>
      <div class="bar" aria-hidden="true">
        <div class="bar-fill" class:done style={`width: ${percent}%`} />
      </div>
      <button
        class="goal-button"
        type="button"
        on:click={() => (showGoalPicker = !showGoalPicker)}
      >
        Tagesziel: {goal} {goal === 1 ? "Lektion" : "Lektionen"} ✎
      </button>
    </div>
  </div>

  {#if showGoalPicker}
    <div class="goal-picker">
      {#each GOAL_OPTIONS as option}
        <button
          type="button"
          class:selected={option === goal}
          on:click={() => {
            setGoal(option)
            showGoalPicker = false
          }}>{option}</button
        >
      {/each}
      <span class="goal-picker-hint">Lektionen pro Tag</span>
    </div>
  {/if}

  <div class="week" aria-label="Letzte 7 Tage">
    {#each week as day}
      <div class="day" class:reached={day.reached} class:partial={!day.reached && day.count > 0} class:today={day.isToday}>
        <div class="dot">{day.reached ? "✓" : day.count > 0 ? day.count : ""}</div>
        <div class="day-label">{day.label}</div>
      </div>
    {/each}
  </div>

  {#if task}
    <a class={`task task-${task.kind}`} href={task.href} data-test="daily task">
      <div class="task-text">
        <div class="task-kicker">Tagesaufgabe · {task.label}</div>
        <div class="task-title">{task.title}</div>
        <div class="task-hint">{task.hint}</div>
      </div>
      <div class="task-go">Los ›</div>
    </a>
  {/if}

  {#if reminder}
    <div class="reminder" data-test="reminder">
      <label class="reminder-toggle">
        <input
          type="checkbox"
          checked={reminder.enabled}
          on:change={(event) => saveReminder(event.target.checked, reminder.hour)}
        />
        <span>🔔 Tägliche Erinnerung</span>
      </label>
      <select
        value={reminder.hour}
        disabled={!reminder.enabled}
        on:change={(event) => saveReminder(true, event.target.value)}
      >
        {#each REMINDER_HOURS as hour}
          <option value={hour}>{hour}:00 Uhr</option>
        {/each}
      </select>
    </div>
    {#if reminder.enabled && reminder.allowed === false}
      <div class="reminder-hint">
        Benachrichtigungen sind für Verda Stelo blockiert. Bitte in den
        Android-Einstellungen erlauben.
      </div>
    {:else if reminder.enabled}
      <div class="reminder-hint">
        Nur wenn dein Tagesziel bis dahin noch nicht erreicht ist.
      </div>
    {/if}
  {/if}

  {#if best > 1}
    <div class="best">Längste Serie: {best} Tage</div>
  {/if}
</section>

<style>
  .daily {
    background: white;
    border-radius: 14px;
    padding: 18px 18px 14px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
    max-width: 720px;
    margin: 0 auto;
  }
  .top {
    display: flex;
    align-items: center;
    gap: 18px;
  }
  .streak {
    display: flex;
    flex-direction: column;
    align-items: center;
    min-width: 64px;
    filter: grayscale(1);
    opacity: 0.55;
  }
  .streak.active {
    filter: none;
    opacity: 1;
  }
  .flame {
    font-size: 2rem;
    line-height: 1;
  }
  .streak-number {
    font-size: 1.6rem;
    font-weight: 700;
    line-height: 1.1;
    color: #e8590c;
  }
  .streak-label {
    font-size: 0.8rem;
    color: #666;
  }
  .today {
    flex: 1;
  }
  .today-label {
    font-weight: 600;
    margin-bottom: 6px;
  }
  .bar {
    height: 14px;
    border-radius: 7px;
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
  .goal-button {
    margin-top: 6px;
    border: none;
    background: none;
    color: #325f74;
    font-size: 0.85rem;
    padding: 0;
    cursor: pointer;
  }
  .goal-picker {
    display: flex;
    gap: 8px;
    align-items: center;
    margin-top: 10px;
    flex-wrap: wrap;
  }
  .goal-picker button {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    border: 2px solid #325f74;
    background: white;
    color: #325f74;
    font-weight: 700;
    cursor: pointer;
  }
  .goal-picker button.selected {
    background: #325f74;
    color: white;
  }
  .goal-picker-hint {
    font-size: 0.85rem;
    color: #666;
  }
  .week {
    display: flex;
    justify-content: space-between;
    margin: 16px 0 12px;
  }
  .day {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    flex: 1;
  }
  .dot {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: #ece7df;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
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
    padding: 12px 16px;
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
    font-size: 1.25rem;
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
  .reminder {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-top: 12px;
    padding-top: 12px;
    border-top: 1px solid #ece7df;
  }
  .reminder-toggle {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    cursor: pointer;
  }
  .reminder-toggle input {
    width: 20px;
    height: 20px;
  }
  .reminder select {
    font: inherit;
    padding: 4px 6px;
    border-radius: 8px;
    border: 1px solid #ccc;
    background: white;
  }
  .reminder-hint {
    margin-top: 6px;
    font-size: 0.8rem;
    color: #666;
  }
  .best {
    margin-top: 10px;
    font-size: 0.8rem;
    color: #666;
    text-align: center;
  }
</style>
