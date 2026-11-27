import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

// Un graphique = un numéro + la liste des mesures qu'il affiche
export interface ChartConfig {
  id: number
  measureIds: string[]
}

export const useChartsStore = defineStore('charts', () => {
  // Les graphiques existants (deux au départ, comme sur la maquette)
  const charts = ref<ChartConfig[]>([
    { id: 1, measureIds: ['latency', 'messages'] },
    { id: 2, measureIds: ['clients'] },
  ])

  // Le graphique « actif » : celui qui reçoit les mesures cochées
  const activeChartId = ref(1)
  let nextId = 3

  // Le graphique actif, retrouvé à partir de son numéro
  const activeChart = computed(() => charts.value.find((c) => c.id === activeChartId.value))

  function setActive(id: number) {
    activeChartId.value = id
  }

  // Coche/décoche une mesure sur le graphique actif
  function toggleMeasure(measureId: string) {
    const chart = activeChart.value
    if (!chart) return
    const index = chart.measureIds.indexOf(measureId)
    if (index === -1) {
      chart.measureIds.push(measureId) // pas encore présente : on l'ajoute
    } else {
      chart.measureIds.splice(index, 1) // déjà présente : on la retire
    }
  }

  // Pour l'étape suivante : ajouter un graphique vide
  function addChart() {
    charts.value.push({ id: nextId, measureIds: [] })
    activeChartId.value = nextId
    nextId++
  }

  // Supprime un graphique (on en garde toujours au moins un)
  function removeChart(id: number) {
    if (charts.value.length <= 1) return
    charts.value = charts.value.filter((c) => c.id !== id)

    // Si on a supprimé le graphique actif, le premier restant devient actif
    if (activeChartId.value === id) {
      const first = charts.value[0]
      if (first) activeChartId.value = first.id
    }
  }

  return { charts, activeChartId, activeChart, setActive, toggleMeasure, addChart, removeChart }
})
