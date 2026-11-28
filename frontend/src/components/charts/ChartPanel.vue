<script setup lang="ts">
import { ref, computed } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart } from 'echarts/charts'
import {
  GridComponent,
  TooltipComponent,
  LegendComponent,
  DataZoomComponent,
} from 'echarts/components'
import type { EChartsOption } from 'echarts'
import VChart from 'vue-echarts'
import type { Measure } from '../../types/experiment'

// On déclare seulement les morceaux d'ECharts utilisés
use([
  CanvasRenderer,
  LineChart,
  GridComponent,
  TooltipComponent,
  LegendComponent,
  DataZoomComponent,
])

// Ce que le composant reçoit de la page
const props = defineProps<{
  measures: Measure[] // les mesures à tracer
  labels: string[] // les heures (axe horizontal)
  values: Record<string, number[]> // les valeurs de chaque mesure
}>()

// Mode de zoom de CE graphique : aucun, sur le temps (x) ou sur les valeurs (y)
type ZoomMode = 'none' | 'x' | 'y'
const zoomMode = ref<ZoomMode>('none')

// Clic sur un bouton : on active le mode, ou on le désactive s'il était déjà actif
function toggleZoom(mode: 'x' | 'y') {
  zoomMode.value = zoomMode.value === mode ? 'none' : mode
}

// Référence vers le graphique, pour pouvoir lui envoyer des ordres
const chartRef = ref<InstanceType<typeof VChart> | null>(null)

// Remet les deux zooms à 0 % - 100 % (vue complète)
function resetZoom() {
  chartRef.value?.dispatchAction({ type: 'dataZoom', dataZoomIndex: 0, start: 0, end: 100 })
  chartRef.value?.dispatchAction({ type: 'dataZoom', dataZoomIndex: 1, start: 0, end: 100 })
}

// La description du graphique, recalculée si les props ou le mode changent
const option = computed<EChartsOption>(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: props.measures.map((m) => m.label), top: 0, right: 10 },
  grid: { left: 45, right: 20, top: 40, bottom: 30 },
  xAxis: { type: 'category', data: props.labels, boundaryGap: false },
  yAxis: { type: 'value' },
  dataZoom: [
    {
      // Zoom sur le temps (axe horizontal)
      type: 'inside',
      xAxisIndex: 0,
      disabled: zoomMode.value !== 'x',
      filterMode: 'filter',
    },
    {
      // Zoom sur les valeurs (axe vertical)
      type: 'inside',
      yAxisIndex: 0,
      disabled: zoomMode.value !== 'y',
      filterMode: 'none',
    },
  ],
  series: props.measures.map((m) => ({
    name: m.label,
    type: 'line' as const,
    smooth: true,
    showSymbol: false,
    data: props.values[m.id],
    itemStyle: { color: m.color },
    lineStyle: { color: m.color },
    // Dans l'infobulle : valeur + unité (ex. « 142 ms »)
    tooltip: { valueFormatter: (value) => `${value}${m.unit ? ' ' + m.unit : ''}` },
  })),
}))
</script>

<template>
  <div>
    <VChart ref="chartRef" :option="option" autoresize style="height: 220px" />

    <div class="zoom-buttons">
      <button
        type="button"
        class="btn-secondary"
        :class="{ active: zoomMode === 'x' }"
        @click="toggleZoom('x')"
      >
        Zoom horizontal
      </button>
      <button
        type="button"
        class="btn-secondary"
        :class="{ active: zoomMode === 'y' }"
        @click="toggleZoom('y')"
      >
        Zoom vertical
      </button>
      <button type="button" class="btn-secondary" @click="resetZoom">Réinitialiser</button>
    </div>

    <p v-if="zoomMode === 'x'" class="zoom-hint">
      Molette : zoom sur le temps. Glisser : se déplacer dans le temps.
    </p>
    <p v-else-if="zoomMode === 'y'" class="zoom-hint">
      Molette : zoom sur les valeurs. Glisser : se déplacer vers le haut ou le bas.
    </p>
  </div>
</template>

<style scoped>
.zoom-buttons {
  display: flex;
  gap: 0.75rem;
  margin-top: 0.75rem;
}

.zoom-hint {
  margin: 0.5rem 0 0;
  color: #9ca3af;
  font-size: 0.7rem;
}
</style>
