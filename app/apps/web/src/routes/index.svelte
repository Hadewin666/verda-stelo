<script lang="ts">
  import { onMount } from "svelte"
  import Mascot from "../components/NewMascot.svelte"

  const courseHref = "course/esperanto-de/"

  onMount(() => {
    window.location.replace(courseHref)
  })
</script>

<svelte:head>
  <title>Verda Stelo – Esperanto lernen</title>
  <meta name="description" content="Esperanto lernen mit LibreLingo – täglich ein paar Minuten." />
</svelte:head>

<main class="landing">
  <div class="mascot"><Mascot shadow={false} glow={true} /></div>
  <h1>Verda Stelo</h1>
  <p>Esperanto lernen – täglich ein paar Minuten. Saluton! 👋</p>
  <a class="start" href={courseHref}>Los geht's</a>
</main>

<style>
  .landing {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
    gap: 12px;
  }
  .mascot {
    width: 160px;
  }
  h1 {
    font-size: 2rem;
    font-weight: 700;
  }
  .start {
    background: #3d9970;
    color: white;
    font-weight: 700;
    padding: 12px 28px;
    border-radius: 10px;
    font-size: 1.2rem;
  }
</style>
