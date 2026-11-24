<script setup lang="ts">
import { ref } from 'vue'
import FileDropzone from '../components/import/FileDropzone.vue'
import ImportStatus from '../components/import/ImportStatus.vue'
import ExperienceList from '../components/import/ExperienceList.vue'

// Fichier choisi par l'utilisateur
const selectedFile = ref<File | null>(null)
// Nom saisi dans le champ
const experimentName = ref('')

function onFileSelected(file: File) {
  selectedFile.value = file
}
</script>

<template>
  <main class="page">
    <section class="card">
      <h2>Importer une expérience</h2>

      <!-- Zone de dépôt -->
      <FileDropzone @file-selected="onFileSelected" />

      <p v-if="selectedFile" class="file-info">
        Fichier choisi : {{ selectedFile.name }} ({{
          (selectedFile.size / 1024 / 1024).toFixed(1)
        }}
        Mo)
      </p>

      <!-- Ligne du formulaire : nom + bouton -->
      <div class="form-row">
        <label for="experiment-name">Nom de l'expérience :</label>
        <input
          id="experiment-name"
          v-model="experimentName"
          type="text"
          placeholder="saisir le nom de l'expérience"
        />
        <button type="button" class="btn-primary">Importer les données</button>
      </div>
      <!-- Ligne des états de l'import -->
      <ImportStatus />
    </section>
    <!-- Deuxième carte : liste des expériences -->
    <section class="card">
      <h2>Mes expériences</h2>
      <ExperienceList />
    </section>
  </main>
</template>

<style scoped>
.page {
  max-width: 1000px;
  margin: 0 auto;
  padding: 8px;
}

.card {
  background: var(--color-card);
  border: 1px solid var(--color-border);
  border-radius: 10px;
  padding: 20px;
}

h2 {
  margin: 0 0 15px;
  font-size: 15px;
}

.file-info {
  margin: 15px 0 0;
  font-size: 15px;
}

.form-row {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-top: 16px;
}

.form-row label {
  font-size: 15px;
  white-space: nowrap;
}

.form-row input {
  flex: 1;
  padding: 9px 8px;
  border: 1px solid var(--color-border);
  border-radius: 6px;
}

.btn-primary {
  background: var(--color-primary);
  color: #fff;
  border: none;
  border-radius: 6px;
  padding: 9px 24px;
  font-weight: 600;
  cursor: pointer;
}

.btn-primary:hover {
  filter: brightness(0.9);
}

.card + .card {
  margin-top: 10px;
}
</style>
