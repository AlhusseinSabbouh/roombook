import { createRouter, createWebHistory } from 'vue-router'
import { session } from '@/stores/session'
import BoardView from '@/views/BoardView.vue'
import LoginView from '@/views/LoginView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/sign-in', name: 'sign-in', component: LoginView, meta: { open: true } },
    { path: '/', name: 'board', component: BoardView },
    { path: '/:other(.*)', redirect: '/' },
  ],
})

router.beforeEach((to) => {
  if (!to.meta.open && !session.token) return { name: 'sign-in' }
})

export default router
