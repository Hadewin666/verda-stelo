<script lang="ts" context="module">
  import { get_skill_data } from "../../../../../course-client"

  export async function preload(page) {
    const { skillName, courseName } = page.params
    // Wiederholungen aus anderen Lektionen braucht das Quiz nicht
    const { reviewChallenges, ...data } = await get_skill_data({ skillName, courseName })
    const { get_course } = await import("../../../../../course-client")
    const { modules } = await get_course({ courseName })
    const skill = modules.flatMap((m) => m.skills).find((s) => s.practiceHref === skillName)
    return { ...data, skillTitle: skill ? skill.title : skillName }
  }
</script>

<script lang="ts">
  // Lektions-Quiz: 10 Fragen ohne Hilfen, Ergebnis in Sternen
  import ChallengeScreen from "../../../../../components/ChallengeScreen.svelte"
  import NavBar from "../../../../../components/NavBar.svelte"

  export let rawChallenges
  export let languageName: string
  export let languageCode: string
  export let specialCharacters: Array<string>
  export let courseURL: string
  export let skillId: string
  export let skillTitle: string
</script>

<svelte:head>
  <title>Quiz: {skillTitle} – Verda Stelo</title>
</svelte:head>

<NavBar />

<ChallengeScreen
  mode="quiz"
  expectedNumberOfChallenges={10}
  {skillId}
  {rawChallenges}
  {languageName}
  {languageCode}
  {specialCharacters}
  {courseURL}
/>
