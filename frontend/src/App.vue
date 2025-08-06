<template>
  <!-- Show login if not authenticated -->
  <Login v-if="!isAuthenticated" @login-success="handleLoginSuccess" />
  
  <!-- Show main app if authenticated -->
  <div v-else class="min-h-screen bg-gray-50 flex flex-col">
    <!-- Navigation -->
    <nav class="bg-white shadow-sm">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16">
          <div class="flex">
            <div class="flex-shrink-0 flex items-center">
              <h1 class="text-xl font-bold text-gray-900">Marks SMS System</h1>
            </div>
            <div class="hidden sm:ml-6 sm:flex sm:space-x-8 items-center justify-center">
              <router-link
              to="/"
              class="border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm"
              :class="{ 'border-blue-500 text-gray-900': $route.name === 'dashboard' }"
              >
              Dashboard
              </router-link>
              <router-link
              to="/students"
              class="border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm"
              :class="{ 'border-blue-500 text-gray-900': $route.name === 'students' }"
              >
              Students
              </router-link>
              <router-link
              to="/marks"
              class="border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm"
              :class="{ 'border-blue-500 text-gray-900': $route.name === 'marks' }"
              >
              Marks
              </router-link>
              <router-link
              to="/settings"
              class="border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm"
              :class="{ 'border-blue-500 text-gray-900': $route.name === 'settings' }"
              >
              Settings
              </router-link>
            </div>
          </div>
          
          <!-- User menu -->
          <div class="flex items-center">
            <span class="text-sm text-gray-700 mr-4">
              Welcome, {{ user?.username || 'User' }}
            </span>
            <button
              @click="handleLogout"
              class="text-gray-500 hover:text-gray-700 px-3 py-2 rounded-md text-sm font-medium"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>

    <!-- Main content -->
    <main class="py-6 sm:px-6 lg:px-8 flex-1">
      <div class="max-w-6xl mx-auto">
        <router-view />
      </div>
    </main>

    <!-- Footer -->
    <Footer />
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useAuth } from './composables/useAuth'
import Login from './components/Login.vue'
import Footer from './components/Footer.vue'

const { isAuthenticated, user, logout, initializeAuth } = useAuth()

const handleLoginSuccess = () => {
  // Authentication state will be updated automatically by useAuth
  console.log('Login successful')
}

const handleLogout = () => {
  logout()
}

// Initialize auth state on app mount
onMounted(() => {
  initializeAuth()
})
</script>
