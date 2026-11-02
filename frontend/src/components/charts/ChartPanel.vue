<script setup lang="ts">
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import VChart from 'vue-echarts'

use([CanvasRenderer, LineChart, GridComponent, TooltipComponent, LegendComponent])

const option = {
  tooltip: { trigger: 'axis' },
  legend: { data: ['Latence'] },
  xAxis: { type: 'category', data: ['10:00', '10:02', '10:04', '10:06', '10:08'] },
  yAxis: { type: 'value' },
  series: [{ name: 'Latence', type: 'line', data: [120, 142, 135, 150, 128] }],
}
</script>

<template>
  <VChart :option="option" style="height: 300px" />
</template>
