<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
</script>
<template>
  <header>
    <nav>
      <RouterLink to="/importer">Importer</RouterLink>
      <RouterLink to="/visualiser/1">Visualiser</RouterLink>
      <RouterLink to="/comparer">Comparer</RouterLink>
    </nav>
  </header>

  <RouterView />
</template>
