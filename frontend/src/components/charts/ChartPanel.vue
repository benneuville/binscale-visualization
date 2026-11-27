<script setup lang="ts">
import { computed } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import type { EChartsOption } from 'echarts'
import VChart from 'vue-echarts'
import type { Measure } from '../../types/experiment'

// On déclare seulement les morceaux d'ECharts utilisés
use([CanvasRenderer, LineChart, GridComponent, TooltipComponent, LegendComponent])

// Ce que le composant reçoit de la page
const props = defineProps<{
  measures: Measure[] // les mesures à tracer
  labels: string[] // les heures (axe horizontal)
  values: Record<string, number[]> // les valeurs de chaque mesure
}>()

// La description du graphique, recalculée si les props changent
const option = computed<EChartsOption>(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: props.measures.map((m) => m.label), top: 0, right: 10 },
  grid: { left: 45, right: 20, top: 40, bottom: 30 },
  xAxis: { type: 'category', data: props.labels, boundaryGap: false },
  yAxis: { type: 'value' },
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
  <VChart :option="option" autoresize style="height: 220px" />
</template>
