<script lang="ts">
  import { stores } from "@sapper/app"
  import NavBar from "lluis/DeprecatedNavBar/NavBar.svelte"
  import NavBarButtonSet from "lluis/DeprecatedNavBar/NavBarButtonSet.svelte"
  import NavBarItem from "lluis/DeprecatedNavBar/NavBarItem.svelte"
  import Logo from "lluis/Logo.svelte"
  import { daily, getStreak, getToday } from "../daily"

  // Werden von aelteren Seiten noch uebergeben, hier aber nicht mehr gebraucht
  export let hasAuth = false
  export let repositoryURL = null

  const { page } = stores()

  const homepageLink = $page?.params?.courseName
    ? `course/${$page.params.courseName}/`
    : "/"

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
    </NavBarButtonSet>
  </div>
</NavBar>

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
</style>
