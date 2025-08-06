import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import { createPinia } from 'pinia'
import App from './App.vue'
import './style.css'

// Import components
import Dashboard from './components/Dashboard.vue'
import Students from './components/Students.vue'
import Marks from './components/Marks.vue'
import Settings from './components/Settings.vue'

const routes = [
  { path: '/', component: Dashboard, name: 'dashboard' },
  { path: '/students', component: Students, name: 'students' },
  { path: '/marks', component: Marks, name: 'marks' },
  { path: '/settings', component: Settings, name: 'settings' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

const pinia = createPinia()

createApp(App).use(router).use(pinia).mount('#app')
