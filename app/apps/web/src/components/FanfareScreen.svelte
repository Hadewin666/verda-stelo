<script lang="ts">
  import { scale } from "svelte/transition"
  import db from "../db/db"
  import savePractice from "../db/skill/savePractice"
  import sound from "../media/sound"
  import hotkeys from "hotkeys-js"
  import { onMount } from "svelte"
  import { goto } from "@sapper/app"
  import Mascot from "./Mascot.svelte"
  import { daily, getStreak, getToday, recordLesson } from "../daily"
  import Button from "lluis/DeprecatedButton.svelte"
  import Column from "lluis/Column.svelte"
  import Columns from "lluis/Columns.svelte"
  import Title from "lluis/Title.svelte"

  export let courseURL
  export let skillId
  export let stats

  onMount(async () => {
    sound.fanfare.play()
  })

  onMount(async () => {
    if (stats.correct > 0) recordLesson()
    await savePractice(db, { id: skillId, ...stats })
  })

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

<section class="hero is-fullheight-with-navbar">
  <div class="hero-body">
    <div class="container" in:scale>
      <Columns>
        <Column size="3/5">
          <div class="mascot">
            <Mascot />
          </div>
        </Column>
        <Column size="2/5">
          <div class="is-centered-mobile">
            <Title size={2} sizeMobile="3" multiline>Lektion geschafft!</Title>
            <Title size={2} isSubtitle={true} multiline>
              {stats.correct}
              {stats.correct === 1 ? "Aufgabe" : "Aufgaben"} richtig gelöst
            </Title>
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
          </div>
        </Column>
      </Columns>
    </div>
  </div>
</section>

<style type="text/scss">
  @import "../variables";

  .goal-status {
    margin-top: 2em;
    padding: 1em 1.2em;
    border-radius: 12px;
    background: white;
    font-size: 1.05rem;
  }

  .goal-big {
    font-size: 1.4rem;
    font-weight: 700;
    color: #e8590c;
  }

  @include until($tablet) {
    .mascot {
      width: 45%;
      margin: auto;
    }


    .is-centered-mobile {
      text-align: center;
    }
  }
</style>
