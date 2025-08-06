<template>
  <div class="px-4 py-6 sm:px-0">
    <div class="sm:flex sm:items-center">
      <div class="sm:flex-auto">
        <h1 class="text-xl font-semibold text-gray-900">Students</h1>
        <p class="mt-2 text-sm text-gray-700">Manage student information and guardian contacts</p>
      </div>
      <div class="mt-4 sm:mt-0 sm:ml-16 sm:flex-none">
        <button
          @click="showAddModal = true"
          class="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
        >
          Add Student
        </button>
        <button
          @click="showUploadModal = true"
          class="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700"
        >
          Import CSV
        </button>
      </div>
    </div>

    <!-- Filters -->
    <div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-3">
      <div>
        <label class="block text-sm font-medium text-gray-700">Search</label>
        <input
          v-model="searchQuery"
          @input="handleSearch"
          type="text"
          placeholder="Search students..."
          class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
        />
      </div>
      <div>
        <label class="block text-sm font-medium text-gray-700">Class</label>
        <select
          v-model="selectedClass"
          @change="handleClassFilter"
          class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
        >
          <option value="">All Classes</option>
          <option v-for="classroom in classrooms" :key="classroom?.id || 0" :value="classroom?.id">
            {{ classroom?.name || 'Unknown Class' }}
          </option>
        </select>
      </div>
      <div class="flex items-end">
        <button
          @click="() => loadStudents(currentPage)"
          class="inline-flex items-center px-4 py-2 border border-gray-300 shadow-sm text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
        >
          Refresh
        </button>
      </div>
    </div>

    <!-- Students Table -->
    <div class="mt-8 flex flex-col">
      <div class="-my-2 -mx-4 overflow-x-auto sm:-mx-6 lg:-mx-8">
        <div class="inline-block min-w-full py-2 align-middle md:px-6 lg:px-8">
          <div class="overflow-hidden shadow ring-1 ring-black ring-opacity-5 md:rounded-lg">
            <table class="min-w-full divide-y divide-gray-300">
              <thead class="bg-gray-50">
                <tr>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Student
                  </th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Index Number
                  </th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Class
                  </th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Status
                  </th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Guardian
                  </th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                    Phone
                  </th>
                  <th class="relative px-6 py-3">
                    <span class="sr-only">Actions</span>
                  </th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200 bg-white">
                <tr v-for="student in students" :key="student?.id || student?.index_number || Math.random()">
                  <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {{ student?.full_name || 'Unknown Student' }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {{ student?.index_number || 'N/A' }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {{ student?.classroom_name || 'No Class' }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap">
                    <button
                      @click="toggleStudentStatus(student)"
                      :class="[
                        'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium',
                        student?.active 
                          ? 'bg-green-100 text-green-800 hover:bg-green-200' 
                          : 'bg-red-100 text-red-800 hover:bg-red-200'
                      ]"
                    >
                      {{ student?.active ? 'Active' : 'Inactive' }}
                    </button>
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {{ student?.guardian_name || 'N/A' }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {{ student?.guardian_phone || 'N/A' }}
                  </td>
                  <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                    <button
                      @click="editStudent(student)"
                      class="text-blue-600 hover:text-blue-900 mr-3"
                    >
                      Edit
                    </button>
                    <button
                      @click="deleteStudent(student)"
                      class="text-red-600 hover:text-red-900"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>

    <!-- Pagination -->
    <div v-if="totalPages > 1" class="mt-6 flex items-center justify-between">
      <div class="flex items-center text-sm text-gray-700">
        <span>Showing {{ ((currentPage - 1) * pageSize) + 1 }} to {{ Math.min(currentPage * pageSize, totalCount) }} of {{ totalCount }} results</span>
      </div>
      <div class="flex items-center space-x-2">
        <button
          @click="() => loadStudents(currentPage - 1)"
          :disabled="currentPage <= 1"
          :class="[
            'px-3 py-2 text-sm font-medium rounded-md',
            currentPage <= 1 
              ? 'text-gray-400 cursor-not-allowed' 
              : 'text-gray-700 hover:bg-gray-100'
          ]"
        >
          Previous
        </button>
        
        <div class="flex space-x-1">
          <button
            v-for="page in getVisiblePages()"
            :key="page"
            @click="() => loadStudents(page)"
            :class="[
              'px-3 py-2 text-sm font-medium rounded-md',
              page === currentPage
                ? 'bg-blue-600 text-white'
                : 'text-gray-700 hover:bg-gray-100'
            ]"
          >
            {{ page }}
          </button>
        </div>
        
        <button
          @click="() => loadStudents(currentPage + 1)"
          :disabled="currentPage >= totalPages"
          :class="[
            'px-3 py-2 text-sm font-medium rounded-md',
            currentPage >= totalPages 
              ? 'text-gray-400 cursor-not-allowed' 
              : 'text-gray-700 hover:bg-gray-100'
          ]"
        >
          Next
        </button>
      </div>
    </div>

    <!-- Add/Edit Modal -->
    <div v-if="showAddModal || editingStudent" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
      <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
        <div class="mt-3">
          <h3 class="text-lg font-medium text-gray-900 mb-4">
            {{ editingStudent ? 'Edit Student' : 'Add New Student' }}
          </h3>
          <form @submit.prevent="saveStudent">
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Full Name</label>
              <input
                v-model="studentForm.full_name"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Index Number</label>
              <input
                v-model="studentForm.index_number"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Class</label>
              <select
                v-model="studentForm.classroom"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Class</option>
                <option v-for="classroom in classrooms" :key="classroom.id" :value="classroom.id">
                  {{ classroom.name }}
                </option>
              </select>
            </div>
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Guardian Name</label>
              <input
                v-model="studentForm.guardian_name"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Guardian Phone</label>
              <input
                v-model="studentForm.guardian_phone"
                type="tel"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div class="mb-4">
              <label class="flex items-center">
                <input
                  v-model="studentForm.active"
                  type="checkbox"
                  class="rounded border-gray-300 text-blue-600 shadow-sm focus:border-blue-500 focus:ring-blue-500"
                />
                <span class="ml-2 text-sm font-medium text-gray-700">Active Student</span>
              </label>
            </div>
            <div class="flex justify-end space-x-3">
              <button
                type="button"
                @click="closeModal"
                class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200"
              >
                Cancel
              </button>
              <button
                type="submit"
                class="px-4 py-2 text-sm font-medium text-white bg-blue-600 border border-transparent rounded-md hover:bg-blue-700"
              >
                {{ editingStudent ? 'Update' : 'Add' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>

  <!-- CSV Upload Modal -->
  <div
    v-if="showUploadModal"
    class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50"
  >
    <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
      <div class="mt-3">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Import Students from CSV</h3>
        <div class="mb-4">
          <p class="text-sm text-gray-600 mb-2">
            Upload a CSV file with the following columns:
          </p>
          <ul class="text-xs text-gray-500 mb-2 list-disc list-inside">
            <li>first_name</li>
            <li>last_name</li>
            <li>index_number</li>
            <li>classroom_id</li>
            <li>guardian_phone</li>
          </ul>
          <div class="mb-4">
            <button
              @click="downloadSampleCSV"
              class="text-blue-600 hover:text-blue-800 text-sm underline mb-2 block"
            >
              📥 Download Sample CSV File
            </button>
            <input
              ref="fileInput"
              type="file"
              accept=".csv"
              @change="handleFileSelect"
              class="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
            />
          </div>
        <div class="flex justify-end space-x-3">
          <button
            type="button"
            @click="closeUploadModal"
            class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200"
          >
            Cancel
          </button>
          <button
            @click="uploadCSV"
            :disabled="!selectedFile"
            class="px-4 py-2 text-sm font-medium text-white bg-green-600 border border-transparent rounded-md hover:bg-green-700 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Upload
          </button>
        </div>
      </div>
    </div>
  </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '../composables/useApi'
import type { Student, StudentListItem, Classroom, StudentForm } from '../types'

const { api } = useApi()

// Reactive data
const students = ref<StudentListItem[]>([])
const classrooms = ref<Classroom[]>([])
const showAddModal = ref(false)
const showUploadModal = ref(false)
const selectedFile = ref<File | null>(null)
const fileInput = ref<HTMLInputElement | null>(null)
const editingStudent = ref<Student | null>(null)
const loading = ref(false)
const searchQuery = ref('')
const selectedClass = ref<number | null>(null)

// Pagination
const currentPage = ref(1)
const totalCount = ref(0)
const pageSize = ref(20)
const totalPages = ref(0)

// Form data
const studentForm = ref<StudentForm>({
  index_number: '',
  full_name: '',
  guardian_name: '',
  guardian_phone: '',
  classroom: 0,
  active: true
})

// Methods
const loadStudents = async (page: number = 1) => {
  try {
    loading.value = true
    
    // Build query parameters
    const params = new URLSearchParams()
    params.append('page', page.toString())
    
    if (searchQuery.value.trim()) {
      params.append('search', searchQuery.value.trim())
    }
    
    if (selectedClass.value) {
      params.append('classroom', selectedClass.value.toString())
    }
    
    const response = await api.get(`/students/?${params.toString()}`)
    console.log('Students API response:', response.data)
    
    students.value = response.data.results || []
    totalCount.value = response.data.count || 0
    totalPages.value = Math.ceil(totalCount.value / pageSize.value)
    currentPage.value = page
    
    console.log('Students loaded:', students.value.length, 'Total:', totalCount.value)
  } catch (error) {
    console.error('Error loading students:', error)
  } finally {
    loading.value = false
  }
}

const loadClassrooms = async () => {
  try {
    const response = await api.get('/classrooms/')
    console.log('Classrooms API response:', response.data)
    classrooms.value = response.data.results || []
    console.log('Classrooms loaded:', classrooms.value.length)
  } catch (error) {
    console.error('Error loading classrooms:', error)
  }
}

const editStudent = async (student: StudentListItem) => {
  try {
    // Fetch full student details for editing
    const response = await api.get(`/students/${student.id}/`)
    console.log('Full student data:', response.data)
    const fullStudent = response.data
    
    editingStudent.value = fullStudent
    studentForm.value = {
      index_number: fullStudent.index_number || '',
      full_name: fullStudent.full_name || '',
      guardian_name: fullStudent.guardian_name || '',
      guardian_phone: fullStudent.guardian_phone || '',
      classroom: fullStudent.classroom || 0,
      active: fullStudent.active !== undefined ? fullStudent.active : true
    }
    console.log('Form populated with:', studentForm.value)
  } catch (error) {
    console.error('Error loading student details:', error)
  }
}

const deleteStudent = async (student: StudentListItem) => {
  if (confirm(`Are you sure you want to delete ${student.full_name}?`)) {
    try {
      await api.delete(`/students/${student.id}/`)
      await loadStudents()
    } catch (error) {
      console.error('Error deleting student:', error)
    }
  }
}

const toggleStudentStatus = async (student: StudentListItem) => {
  try {
    const updatedData = {
      ...student,
      active: !student.active
    }
    
    await api.put(`/students/${student.id}/`, updatedData)
    
    // Update the local state
    const index = students.value.findIndex(s => s.id === student.id)
    if (index !== -1) {
      students.value[index].active = !students.value[index].active
    }
    
    console.log(`Student ${student.full_name} status changed to ${!student.active ? 'Active' : 'Inactive'}`)
  } catch (error) {
    console.error('Error toggling student status:', error)
    alert('Error updating student status. Please try again.')
  }
}

const saveStudent = async () => {
  try {
    if (editingStudent.value) {
      await api.put(`/students/${editingStudent.value.id}/`, studentForm.value)
    } else {
      await api.post('/students/', studentForm.value)
    }
    closeModal()
    await loadStudents()
  } catch (error) {
    console.error('Error saving student:', error)
  }
}

const closeModal = () => {
  showAddModal.value = false
  editingStudent.value = null
  studentForm.value = {
    index_number: '',
    full_name: '',
    guardian_name: '',
    guardian_phone: '',
    classroom: 0,
    active: true
  }
}

// Pagination helper
const getVisiblePages = () => {
  const delta = 2
  const pages = []
  const rangeStart = Math.max(1, currentPage.value - delta)
  const rangeEnd = Math.min(totalPages.value, currentPage.value + delta)
  
  for (let i = rangeStart; i <= rangeEnd; i++) {
    pages.push(i)
  }
  
  return pages
}

// Search and filter handlers
const handleSearch = () => {
  currentPage.value = 1
  loadStudents(1)
}

const handleClassFilter = () => {
  currentPage.value = 1
  loadStudents(1)
}

// CSV Upload handlers
const handleFileSelect = (event: Event) => {
  const target = event.target as HTMLInputElement
  selectedFile.value = target.files?.[0] || null
}

const closeUploadModal = () => {
  showUploadModal.value = false
  selectedFile.value = null
  if (fileInput.value) {
    fileInput.value.value = ''
  }
}

const uploadCSV = async () => {
  if (!selectedFile.value) return

  try {
    const formData = new FormData()
    formData.append('file', selectedFile.value)

    const response = await api.post('/students/import_csv/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })

    if (response.data.success) {
      alert(`Successfully imported ${response.data.created_count} students`)
      if (response.data.errors.length > 0) {
        console.log('Import errors:', response.data.errors)
        alert(`Some rows had errors. Check console for details.`)
      }
      closeUploadModal()
      loadStudents()
    }
  } catch (error: any) {
    console.error('CSV upload error:', error)
    alert(error.response?.data?.error || 'Failed to upload CSV file')
  }
}

const downloadSampleCSV = () => {
  const csvContent = `first_name,last_name,index_number,classroom_id,guardian_phone
John,Doe,STU001,1,233244071872
Jane,Smith,STU002,1,233244071873
Michael,Johnson,STU003,2,233244071874
Sarah,Williams,STU004,2,233244071875
David,Brown,STU005,3,233244071876`

  const blob = new Blob([csvContent], { type: 'text/csv' })
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = 'sample_students_import.csv'
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)
  window.URL.revokeObjectURL(url)
}

onMounted(() => {
  loadStudents()
  loadClassrooms()
})
</script>
