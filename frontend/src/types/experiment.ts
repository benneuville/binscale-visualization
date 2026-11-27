// Description d'une expérience importée
export interface Experiment {
  id: number
  name: string
  date: string
  eventCount: number
}
// Une mesure affichable sur un graphique (ex. la latence)
export interface Measure {
  id: string // identifiant interne, ex. 'latency'
  label: string // texte affiché, ex. 'Latence'
  unit: string // unité, ex. 'ms' (vide si aucune)
  color: string // couleur de la courbe
}
