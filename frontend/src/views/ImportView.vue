<script setup lang="ts">
import { ref } from 'vue'
import importFile from '../components/import/importFile.vue'

const selectedFile = ref<File | null>(null)

function onFileSelected(file: File) {
  selectedFile.value = file
}
</script>
<template>
  <main>
    <h1>Importer une expérience</h1>
    <importFile @file-selected="onFileSelected" />
    <p v-if="selectedFile">
      Fichier choisi : {{ selectedFile.name }} ({{
        (selectedFile.size / 1024 / 1024).toFixed(1)
      }}
      Mo)
    </p>
  </main>
</template>
