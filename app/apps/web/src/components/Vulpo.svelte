<script lang="ts">
  // Vulpo, das Maskottchen (Bilder in static/images/vulpo)
  export let pose = "stehen"
  export let size = "6rem"
  export let alt = ""
</script>

<img
  class="vulpo"
  src={`images/vulpo/${pose}.webp`}
  {alt}
  aria-hidden={alt ? undefined : "true"}
  style={`width: ${size}`}
  draggable="false"
  data-test={`vulpo ${pose}`}
/>

<style>
  .vulpo {
    display: block;
    height: auto;
    user-select: none;
    -webkit-user-drag: none;
  }
</style>
