<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import type { Experiment } from '../../types/experiment'

// Données fictives (le backend les fournira plus tard)
const experiments: Experiment[] = [
  { id: 1, name: 'Expérience 1', date: '15/11/2026', eventCount: 223000 },
  { id: 2, name: 'Expérience 2', date: '16/11/2026', eventCount: 187400 },
  { id: 3, name: 'Expérience 3', date: '17/11/2026', eventCount: 201950 },
]

// Identifiants des expériences cochées
const selectedIds = ref<number[]>([])
</script>

<template>
  <table class="table">
    <!-- Largeur de chaque colonne, calée sur la maquette -->
    <colgroup>
      <col style="width: 8%" />
      <col style="width: 36%" />
      <col style="width: 19%" />
      <col style="width: 25%" />
      <col style="width: 12%" />
    </colgroup>
    <thead>
      <tr>
        <th></th>
        <th>Nom</th>
        <th>Date</th>
        <th>Taille</th>
        <th></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="exp in experiments" :key="exp.id">
        <td>
          <input v-model="selectedIds" type="checkbox" :value="exp.id" />
        </td>
        <td>{{ exp.name }}</td>
        <td>{{ exp.date }}</td>
        <td>{{ exp.eventCount.toLocaleString('fr-FR') }} événements</td>
        <td>
          <RouterLink :to="`/visualiser/${exp.id}`" class="btn-outline">Ouvrir</RouterLink>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<style scoped>
.table {
  width: 100%;
  border-collapse: collapse;
  table-layout: fixed;
}

th {
  text-align: left;
  font-size: 7px;
  font-weight: 700;
  color: #9ca3af;
  padding: 5px 8px;
}

td {
  font-size: 13px;
  padding: 7px 8px;
  border-top: 1px solid var(--color-border);

  padding: 5px 8px;
  border-top: 1px solid var(--color-border);
}

input[type='checkbox'] {
  width: 24px;
  height: 24px;
  cursor: pointer;
}

.btn-outline {
  display: block;
  width: 100%;
  text-align: center;
  background: #fff;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: 8px 0;
  font-size: 9px;
  color: var(--color-text);
  text-decoration: none;
  cursor: pointer;
}

.btn-outline:hover {
  background: var(--color-bg);
}
</style>
