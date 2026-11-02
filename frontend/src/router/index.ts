import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/Importer',
      name: 'Import',
      component: () => import('../views/ImportView.vue'),
    },
    {
      path: '/Visualiser/:id',
      name: 'Visualize',
      component: () => import('../views/VisualizeView.vue'),
    },
    {
      path: '/Comparer',
      name: 'Compare',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      component: () => import('../views/CompareView.vue'),
    },
  ],
})

export default router
