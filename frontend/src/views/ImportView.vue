<script setup lang="ts">
import { ref } from 'vue'
import importFile from '../components/import/importFile.vue'

const selectedFile = ref<File | null>(null)

function onFileSelected(file: File) {
  selectedFile.value = file
}
</script>

<template>
  <main class="page">
    <section class="card">
      <h2>Importer une expérience</h2>
      <importFile @file-selected="onFileSelected" />
      <p v-if="selectedFile" class="file-info">
        Fichier choisi : {{ selectedFile.name }} ({{
          (selectedFile.size / 1024 / 1024).toFixed(1)
        }}
        Mo)
      </p>
    </section>
  </main>
</template>

<style scoped>
.page {
  max-width: 1000px;
  margin: 0 auto;
  padding: 1.5rem;
}

.card {
  background: var(--color-card);
  border: 1px solid var(--color-border);
  border-radius: 10px;
  padding: 1.5rem;
}

h2 {
  margin-left: 50px;
  font-size: 16px;
}

.file-info {
  margin: 1rem 0 0;
  font-size: 0.9rem;
}
</style>
