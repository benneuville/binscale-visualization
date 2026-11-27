import type { Measure } from '../types/experiment'

// Expériences proposées dans la liste déroulante
export const demoExperiments = [
  { id: 1, name: 'Expérience 1' },
  { id: 2, name: 'Expérience 2' },
  { id: 3, name: 'Expérience 3' },
]

// Les mesures disponibles
export const measures: Measure[] = [
  { id: 'latency', label: 'Latence', unit: 'ms', color: '#2f6fde' },
  { id: 'messages', label: 'Nombre de messages', unit: '', color: '#7c4dcc' },
  { id: 'clients', label: 'Nombre de clients', unit: '', color: '#2f9e5b' },
  { id: 'throughput', label: 'Débit', unit: 'msg/s', color: '#e08a1e' },
]

// Les heures affichées sur l'axe horizontal
export const timeLabels = ['10:00', '10:02', '10:04', '10:06', '10:08', '10:10']

// Les valeurs de chaque mesure, une valeur par heure (même ordre que timeLabels)
export const demoValues: Record<string, number[]> = {
  latency: [120, 135, 142, 150, 138, 128],
  messages: [95, 110, 118, 125, 112, 100],
  clients: [40, 45, 52, 55, 50, 47],
  throughput: [70, 82, 90, 95, 88, 80],
}
