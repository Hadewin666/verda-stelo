<script lang="ts">
  import { scale } from "svelte/transition"
  import db from "../db/db"
  import savePractice from "../db/skill/savePractice"
  import sound from "../media/sound"
  import hotkeys from "hotkeys-js"
  import { onMount } from "svelte"
  import { goto } from "@sapper/app"
  import Vulpo from "./Vulpo.svelte"
  import { finishFor, pick, TIPS } from "../vulpo"
  import { daily, getStreak, getToday, recordLesson } from "../daily"
  import Button from "lluis/DeprecatedButton.svelte"
  import { starsFor, saveQuizResult, STAR_RULES } from "../quiz"

  export let courseURL
  export let skillId
  export let stats
  export let mode = "lesson"
  export let total = 0

  const quiz = mode === "quiz"
  const mistakes = stats.incorrect + stats.skipped
  const stars = quiz ? starsFor(mistakes) : 0
  let newBest = false

  onMount(async () => {
    sound.fanfare.play()
  })

  onMount(async () => {
    if (quiz) newBest = saveQuizResult(skillId, stars) && stars > 0
    if (stats.correct > 0) recordLesson()
    await savePractice(db, { id: skillId, ...stats })
  })

  const QUIZ_FINISH = [
    { pose: "traurig", text: "Diesmal nicht bestanden. Übe die Lektion und versuch es noch mal!" },
    { pose: "daumen", text: "Bestanden! Da geht noch mehr." },
    { pose: "stern", text: "Bonege! Fast perfekt." },
    { pose: "jubeln", text: "Perfekte! Alle Fragen richtig." },
  ]
  const finish = quiz ? QUIZ_FINISH[stars] : finishFor(stats)
  const tip = pick(TIPS)

  $: streak = getStreak($daily)
  $: today = getToday($daily)
  $: goal = $daily.goal

  onMount(() => {
    hotkeys.unbind("enter")
    hotkeys("enter", () => {
      goto(courseURL)
    })
  })
</script>

<section class="fanfare" in:scale>
  <div class="vulpo-big"><Vulpo pose={finish.pose} size="11rem" alt="Vulpo" /></div>
  {#if quiz}
    <h1 class="title-big" class:failed={stars === 0}>{stars > 0 ? "Quiz bestanden!" : "Quiz nicht bestanden"}</h1>
    <div class="stars" aria-label={`${stars} von 3 Sternen`} data-test="quiz stars">
      {#each [1, 2, 3] as n}
        <span class="star" class:on={n <= stars} style={`animation-delay: ${0.25 + n * 0.2}s`}>★</span>
      {/each}
    </div>
    <p class="vulpo-says">{finish.text}</p>
    <p class="score">
      {stats.correct} von {total} richtig{newBest ? " · neuer Rekord!" : ""}
    </p>
    <p class="rules">{STAR_RULES}</p>
  {:else}
    <h1 class="title-big">Lektion geschafft!</h1>
    <p class="vulpo-says">{finish.text}</p>
    <p class="score">
      {stats.correct}
      {stats.correct === 1 ? "Aufgabe" : "Aufgaben"} richtig gelöst
    </p>
  {/if}
  <Button size="medium" href={courseURL} style="primary">
    Zurück zur Übersicht
  </Button>

  <div class="goal-status" data-test="goal status">
    {#if today >= goal}
      <div class="goal-big">🔥 {streak} {streak === 1 ? "Tag" : "Tage"} in Folge</div>
      <div>Tagesziel erreicht ({today}/{goal}). Ĝis morgaŭ! 👋</div>
    {:else}
      <div class="goal-big">Tagesziel: {today}/{goal}</div>
      <div>
        Noch {goal - today}
        {goal - today === 1 ? "Lektion" : "Lektionen"} für heute.
      </div>
    {/if}
  </div>

  <div class="tip" data-test="vulpo tip">
    <Vulpo pose="lesen" size="3.6rem" />
    <div>
      <div class="tip-title">Vulpos Tipp</div>
      <div>{tip}</div>
    </div>
  </div>
</section>

<style>
  .fanfare {
    max-width: 520px;
    margin: 0 auto;
    padding: 1rem 1.25rem 3rem;
    text-align: center;
  }
  .vulpo-big {
    display: flex;
    justify-content: center;
    margin-bottom: 0.5rem;
    animation: jump 0.7s ease-out;
  }
  @keyframes jump {
    0% {
      transform: translateY(30px) scale(0.8);
      opacity: 0;
    }
    60% {
      transform: translateY(-8px) scale(1.04);
      opacity: 1;
    }
    100% {
      transform: none;
    }
  }
  .title-big {
    font-size: 1.9rem;
    font-weight: 800;
    color: var(--vs-primary);
    margin: 0;
  }
  .vulpo-says {
    font-size: 1.1rem;
    margin: 0.2rem 0 0.2rem;
    font-weight: 600;
  }
  .score {
    color: var(--vs-text-muted);
    margin: 0 0 1rem;
  }
  .title-big.failed {
    color: var(--vs-warning);
  }
  .stars {
    display: flex;
    justify-content: center;
    gap: 6px;
    margin: 0.3rem 0;
  }
  .star {
    font-size: 3rem;
    line-height: 1;
    color: var(--vs-surface-3);
    animation: pop 0.5s ease-out both;
  }
  .star.on {
    color: var(--vs-star);
    text-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
  }
  @keyframes pop {
    0% {
      transform: scale(0.2) rotate(-30deg);
      opacity: 0;
    }
    70% {
      transform: scale(1.2);
      opacity: 1;
    }
    100% {
      transform: none;
    }
  }
  .rules {
    font-size: 0.8rem;
    color: var(--vs-text-muted);
    margin: -0.6rem 0 1rem;
  }
  .goal-status {
    margin-top: 1.5em;
    padding: 1em 1.2em;
    border-radius: 14px;
    background: var(--vs-surface);
    box-shadow: var(--vs-shadow);
    font-size: 1.05rem;
  }
  .goal-big {
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--vs-accent);
  }
  .tip {
    margin-top: 1em;
    display: flex;
    align-items: center;
    gap: 12px;
    text-align: left;
    padding: 0.8em 1em;
    border-radius: 14px;
    background: var(--vs-primary-soft);
    font-size: 0.95rem;
  }
  .tip :global(img) {
    flex: none;
  }
  .tip-title {
    font-weight: 700;
    color: var(--vs-primary-strong);
  }
</style>
