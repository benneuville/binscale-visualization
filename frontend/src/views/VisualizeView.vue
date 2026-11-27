<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import ChartPanel from '../components/charts/ChartPanel.vue'
import { useChartsStore } from '../stores/charts'
import { demoExperiments, measures, timeLabels, demoValues } from '../data/demo'

// L'identifiant de l'expérience est dans l'adresse : /visualiser/1
const route = useRoute()
const selectedId = ref(Number(route.params.id) || 1)

// Période affichée (champs « Début » et « Fin »)
const startTime = ref('10:00:00')
const endTime = ref('10:10:00')

// Le magasin des graphiques
const store = useChartsStore()

// Retrouve les mesures complètes à partir de leurs identifiants
function measuresOf(ids: string[]) {
  return measures.filter((m) => ids.includes(m.id))
}
</script>

<template>
  <main class="page">
    <!-- Barre du haut : choix de l'expérience -->
    <div class="top-bar">
      <label for="experiment-select">Expérience :</label>
      <select id="experiment-select" v-model="selectedId">
        <option v-for="exp in demoExperiments" :key="exp.id" :value="exp.id">
          {{ exp.name }}
        </option>
      </select>
      <RouterLink to="/comparer" class="btn-secondary">Comparer avec une autre</RouterLink>
    </div>

    <div class="layout">
      <!-- Colonne gauche : les mesures -->
      <aside class="card">
        <h2>Mesures disponibles</h2>
        <ul class="measure-list">
          <li v-for="m in measures" :key="m.id">
            <label>
              <input
                type="checkbox"
                :checked="store.activeChart?.measureIds.includes(m.id)"
                @change="store.toggleMeasure(m.id)"
              />
              {{ m.label }}<span v-if="m.unit"> ({{ m.unit }})</span>
            </label>
          </li>
        </ul>
        <button type="button" class="btn-secondary" @click="store.addChart()">
          + Ajouter un graphique
        </button>
        <p class="hint">Graphique actif : n°{{ store.activeChartId }}</p>
      </aside>

      <!-- Colonne droite : la période et les graphiques -->
      <section>
        <div class="period-row">
          <strong>Période :</strong>
          <input v-model="startTime" type="text" />
          <span>à</span>
          <input v-model="endTime" type="text" />
          <button type="button" class="btn-apply">Appliquer</button>
        </div>

        <article
          v-for="chart in store.charts"
          :key="chart.id"
          class="card chart-card"
          :class="{ active: chart.id === store.activeChartId }"
          @click="store.setActive(chart.id)"
        >
          <div class="chart-header">
            <h2>Graphique {{ chart.id }}</h2>
            <button
              v-if="store.charts.length > 1"
              type="button"
              class="btn-delete"
              title="Supprimer ce graphique"
              @click.stop="store.removeChart(chart.id)"
            >
              ✕
            </button>
          </div>
          <ChartPanel
            v-if="chart.measureIds.length"
            :measures="measuresOf(chart.measureIds)"
            :labels="timeLabels"
            :values="demoValues"
          />
          <p v-else class="empty">Coche une mesure pour l'afficher ici.</p>
          <div class="zoom-buttons">
            <button type="button" class="btn-secondary">Zoom horizontal</button>
            <button type="button" class="btn-secondary">Zoom vertical</button>
          </div>
        </article>
      </section>
    </div>
  </main>
</template>

<style scoped>
.page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
  font-size: 14px;
}

.top-bar {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 1.5rem;
}

.top-bar select {
  font: inherit;
  min-width: 200px;
  padding: 8px 13px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  background: #fff;
}

.layout {
  display: grid;
  grid-template-columns: 240px 1fr;
  gap: 24px;
  align-items: start;
}

.card {
  background: var(--color-card);
  border: 1px solid var(--color-border);
  border-radius: 10px;
  padding: 20px;
}

.card + .card {
  margin-top: 16px;
}

h2 {
  margin: 0 0 16px;
  font-size: 15px;
}

.measure-list {
  list-style: none;
  padding: 0;
  margin: 0 0 24px;
  display: flex;
  flex-direction: column;
  gap: 13px;
}

.measure-list label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.measure-list input {
  width: 17px;
  height: 17px;
  cursor: pointer;
}

.hint {
  margin: 16px 0 0;
  color: #9ca3af;
  font-size: 13px;
}

.period-row {
  display: flex;
  align-items: center;
  gap: 13px;
  margin-bottom: 16px;
}

.period-row input {
  font: inherit;
  width: 120px;
  padding: 8px 13px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
}

.btn-apply {
  background: var(--color-primary);
  color: #fff;
  border: none;
  border-radius: 8px;
  padding: 9px 24px;
  font-weight: 700;
  cursor: pointer;
}

.zoom-buttons {
  display: flex;
  gap: 13px;
  margin-top: 13px;
}

.chart-card {
  cursor: pointer;
}

.chart-card.active {
  border-color: var(--color-primary);
  box-shadow: 0 0 0 1px var(--color-primary);
}

.empty {
  margin: 32px 0;
  text-align: center;
  color: #9ca3af;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.chart-header h2 {
  margin: 0;
}

.btn-delete {
  background: none;
  border: none;
  color: #9ca3af;
  font-size: 16px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 6px;
}

.btn-delete:hover {
  background: #fee2e2;
  color: var(--color-error);
}
</style>
