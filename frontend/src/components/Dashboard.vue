<template>
  <div class="px-4 py-6 sm:px-0">
    <div class="border-4 border-dashed border-gray-200 rounded-lg h-96 p-8">
      <div class="text-center">
        <h2 class="text-2xl font-bold text-gray-900 mb-4">Welcome to Student SMS System</h2>
        <p class="text-gray-600 mb-8">Manage student marks and send SMS notifications to guardians</p>
        
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
          <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Students</h3>
            <p class="text-2xl font-bold text-green-600">{{ stats.activeStudents }}</p>
            <p class="text-sm text-gray-500 mt-1">{{ stats.inactiveStudents }} inactive</p>
          </div>
          
          <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Classes</h3>
            <p class="text-2xl font-bold text-blue-600">{{ stats.activeClasses }}</p>
            <p class="text-sm text-gray-500 mt-1">{{ stats.inactiveClasses }} inactive</p>
          </div>
          
          <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Subjects</h3>
            <p class="text-2xl font-bold text-purple-600">{{ stats.activeSubjects }}</p>
            <p class="text-sm text-gray-500 mt-1">{{ stats.inactiveSubjects }} inactive</p>
          </div>
          
          <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-lg font-semibold text-gray-900 mb-2">SMS Sent</h3>
            <p class="text-3xl font-bold text-red-600">{{ stats.smsSent }}</p>
          </div>
          
          <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Total</h3>
            <p class="text-sm text-gray-600">Students: {{ stats.activeStudents + stats.inactiveStudents }}</p>
            <p class="text-sm text-gray-600">Classes: {{ stats.activeClasses + stats.inactiveClasses }}</p>
            <p class="text-sm text-gray-600">Subjects: {{ stats.activeSubjects + stats.inactiveSubjects }}</p>
          </div>
        </div>
        
        <div class="mt-8">
          <button 
            @click="refreshStats"
            class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
          >
            Refresh Stats
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '../composables/useApi'

const { api } = useApi()

const stats = ref({
  activeStudents: 0,
  inactiveStudents: 0,
  activeClasses: 0,
  inactiveClasses: 0,
  activeSubjects: 0,
  inactiveSubjects: 0,
  smsSent: 0
})

const refreshStats = async () => {
  try {
    // Fetch dashboard statistics
    const studentsResponse = await api.get('/students/')
    const classroomsResponse = await api.get('/classrooms/')
    const subjectsResponse = await api.get('/subjects/')
    const smsLogsResponse = await api.get('/sms-logs/')
    
    // Count active and inactive students
    const allStudents = studentsResponse.data.results || []
    const activeStudents = allStudents.filter((s: any) => s.active === true).length
    const inactiveStudents = allStudents.filter((s: any) => s.active === false).length
    
    // Count active and inactive classes
    const allClassrooms = classroomsResponse.data.results || []
    const activeClasses = allClassrooms.filter((c: any) => c.active === true).length
    const inactiveClasses = allClassrooms.filter((c: any) => c.active === false).length
    
    // Count active and inactive subjects
    const allSubjects = subjectsResponse.data.results || []
    const activeSubjects = allSubjects.filter((s: any) => s.active === true).length
    const inactiveSubjects = allSubjects.filter((s: any) => s.active === false).length
    
    stats.value = {
      activeStudents,
      inactiveStudents,
      activeClasses,
      inactiveClasses,
      activeSubjects,
      inactiveSubjects,
      smsSent: smsLogsResponse.data.count || smsLogsResponse.data.results?.length || 0
    }
  } catch (error) {
    console.error('Failed to fetch stats:', error)
  }
}

onMounted(() => {
  refreshStats()
})
</script>
