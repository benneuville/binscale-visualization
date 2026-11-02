<script setup lang="ts">
import { RouterLink, RouterView } from 'vue-router'
</script>
<template>
  <header class="navbar">
    <span class="logo">BINScale</span>
    <nav>
      <RouterLink to="/importer">Importer</RouterLink>
      <RouterLink to="/visualiser/1">Visualiser</RouterLink>
      <RouterLink to="/comparer">Comparer</RouterLink>
    </nav>
  </header>

  <RouterView />
</template>

<style scoped>
.navbar {
  display: flex;
  border-radius: 6px;
  justify-content: space-between;
  align-items: center;
  background: var(--color-nav);
  padding: 15px 10px;
}

.logo {
  color: #fff;
  font-weight: bold;
  font-size: 20px;
}

nav {
  display: flex;
  gap: 0.5rem;
}

nav a {
  color: #fff;
  font-weight: bold;
  text-decoration: none;
  padding: 15px 50px;
  border-radius: 6px;
  font-size: 15px;
}

nav a.router-link-active {
  background: var(--color-primary);
}
</style>
