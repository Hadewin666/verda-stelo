<script lang="ts">
  import { stores } from "@sapper/app"
  import NavBar from "lluis/DeprecatedNavBar/NavBar.svelte"
  import NavBarButtonSet from "lluis/DeprecatedNavBar/NavBarButtonSet.svelte"
  import NavBarItem from "lluis/DeprecatedNavBar/NavBarItem.svelte"
  import Logo from "lluis/Logo.svelte"
  import { daily, getStreak, getToday } from "../daily"
  import SettingsDialog from "./SettingsDialog.svelte"

  // Werden von aelteren Seiten noch uebergeben, hier aber nicht mehr gebraucht
  export let hasAuth = false
  export let repositoryURL = null

  const { page } = stores()

  const homepageLink = $page?.params?.courseName
    ? `course/${$page.params.courseName}/`
    : "/"

  let showSettings = false

  $: streak = getStreak($daily)
  $: done = getToday($daily) >= $daily.goal
</script>

<NavBar>
  <div slot="left">
    <Logo src="/images/esperanto-logo.svg" alt="Verda Stelo" link={homepageLink} />
  </div>

  <div slot="right">
    <NavBarButtonSet>
      <NavBarItem>
        <span
          class="streak"
          class:done
          title="Serie: Tage in Folge mit erreichtem Tagesziel"
          data-test="navbar streak">🔥 {streak}</span
        >
      </NavBarItem>
      <NavBarItem>
        <button
          type="button"
          class="settings-button"
          title="Einstellungen"
          aria-label="Einstellungen"
          data-test="navbar settings"
          on:click={() => (showSettings = true)}>⚙️</button
        >
      </NavBarItem>
    </NavBarButtonSet>
  </div>
</NavBar>

{#if showSettings}
  <SettingsDialog on:close={() => (showSettings = false)} />
{/if}

<style>
  div {
    height: 100%;
  }
  .streak {
    font-weight: 700;
    font-size: 1.1rem;
    color: white;
    opacity: 0.75;
  }
  .streak.done {
    opacity: 1;
  }
  .settings-button {
    border: none;
    background: none;
    padding: 0 2px;
    font-size: 1.3rem;
    line-height: 1;
    cursor: pointer;
    filter: grayscale(1) brightness(3);
  }
</style>
