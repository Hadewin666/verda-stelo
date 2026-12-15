<script lang="ts">
  import NavBar from "../components/NavBar.svelte"
  import Content from "lluis/Content.svelte"
  import Vulpo from "./Vulpo.svelte"

  export let readmeHTML: string
  export let title: string | null
  export let description: string | null = null
</script>

<svelte:head>
  <title>{title}</title>
  {#if description}
    <meta name="description" content="{description}" />
  {/if}
</svelte:head>

<NavBar />

<section class="md-page">
  <div class="page">
    <div class="container">
      <div class="kopf">
        <Vulpo pose="lesen" size="4.6rem" />
        <div>
          <div class="kicker">Vulpo erklärt</div>
          <h1 class="titel">{title}</h1>
        </div>
      </div>
      <div class="section box">
        <slot />
        <Content>
          {@html readmeHTML}
        </Content>
      </div>
    </div>
  </div>
</section>

<style>
  .page {
    padding: 1rem 1rem 3rem;
  }
  .kopf {
    display: flex;
    align-items: center;
    gap: 12px;
    max-width: 760px;
    margin: 0 auto 0.8rem;
  }
  .kicker {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--vs-text-muted);
  }
  .titel {
    font-size: 1.7rem;
    font-weight: 800;
    color: var(--vs-primary-strong);
    line-height: 1.15;
  }
  .box {
    max-width: 760px;
    margin: 0 auto;
    border-radius: 16px;
    box-shadow: var(--vs-shadow);
    padding: 1.25rem 1.25rem 1.5rem;
  }
</style>
