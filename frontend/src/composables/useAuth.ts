import { ref, computed } from 'vue'
import { useApi } from './useApi'

// Global auth state
const isAuthenticated = ref(false)
const user = ref<any>(null)
const authToken = ref<string | null>(null)

// Initialize from localStorage on module load
const storedToken = localStorage.getItem('auth_token')
const storedUser = localStorage.getItem('user_data')

if (storedToken && storedUser) {
  try {
    authToken.value = storedToken
    user.value = JSON.parse(storedUser)
    isAuthenticated.value = true
  } catch {
    // Clear invalid stored data
    localStorage.removeItem('auth_token')
    localStorage.removeItem('user_data')
  }
}

export const useAuth = () => {
  const { api } = useApi()

  // Check if user is authenticated
  const checkAuth = async () => {
    const token = localStorage.getItem('auth_token')
    if (token) {
      try {
        // Validate token and get user info
        const response = await api.get('/auth/user/')
        isAuthenticated.value = true
        authToken.value = token
        user.value = response.data
      } catch {
        // Token is invalid, clear it
        localStorage.removeItem('auth_token')
        localStorage.removeItem('user_data')
        isAuthenticated.value = false
        authToken.value = null
        user.value = null
      }
    }
  }

    // Login using real Django authentication
  const login = async (credentials: { username: string; password: string }) => {
    try {
      const response = await api.post('/auth/login/', credentials)
      
      if (response.data.token) {
        localStorage.setItem('auth_token', response.data.token)
        localStorage.setItem('user_data', JSON.stringify(response.data.user))
        authToken.value = response.data.token
        isAuthenticated.value = true
        user.value = response.data.user
        return { success: true }
      }
    } catch (error: any) {
      if (error.response?.status === 401) {
        return { success: false, error: 'Invalid username or password' }
      }
      return { success: false, error: error.response?.data?.error || 'Login failed' }
    }
  }

  // Logout
  const logout = async () => {
    try {
      await api.post('/auth/logout/')
    } catch (error) {
      // Ignore logout errors, just clear local state
      console.log('Logout error:', error)
    }
    
    localStorage.removeItem('auth_token')
    localStorage.removeItem('user_data')
    authToken.value = null
    isAuthenticated.value = false
    user.value = null
  }

  // Initialize auth state from localStorage
  const initializeAuth = () => {
    const token = localStorage.getItem('auth_token')
    const userData = localStorage.getItem('user_data')
    
    if (token && userData) {
      try {
        authToken.value = token
        user.value = JSON.parse(userData)
        isAuthenticated.value = true
        // Validate token in background
        checkAuth()
      } catch {
        // Invalid stored data, clear it
        localStorage.removeItem('auth_token')
        localStorage.removeItem('user_data')
      }
    }
  }

  // Initialize auth state
  checkAuth()

  return {
    isAuthenticated: computed(() => isAuthenticated.value),
    user: computed(() => user.value),
    authToken: computed(() => authToken.value),
    login,
    logout,
    checkAuth,
    initializeAuth
  }
}
