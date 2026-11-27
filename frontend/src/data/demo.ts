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

// Les instants des mesures, en secondes depuis minuit :
// un point toutes les 20 s, de 10:00:00 à 10:10:00 (31 points)
const START = 10 * 3600
const STEP = 20
const COUNT = 31
export const timeSeconds: number[] = Array.from({ length: COUNT }, (_, i) => START + i * STEP)

// Fabrique une courbe ondulée, toujours la même (pas d'aléatoire)
function makeSeries(base: number, amplitude: number, phase: number): number[] {
  return timeSeconds.map((_, i) => Math.round(base + amplitude * Math.sin(i / 4 + phase)))
}

// Les valeurs de chaque mesure : une valeur par instant de timeSeconds
export const demoValues: Record<string, number[]> = {
  latency: makeSeries(135, 18, 0),
  messages: makeSeries(110, 15, 1),
  clients: makeSeries(48, 8, 2),
  throughput: makeSeries(82, 12, 3),
}
