<template>
  <div class="px-4 py-6 sm:px-0">
    <div class="sm:flex sm:items-center">
      <div class="sm:flex-auto">
        <h1 class="text-xl font-semibold text-gray-900">Marks Management</h1>
        <p class="mt-2 text-sm text-gray-700">Enter marks manually or import from CSV</p>
      </div>
    </div>

    <!-- Tab Navigation -->
    <div class="mt-6">
      <nav class="flex space-x-8" aria-label="Tabs">
        <button
          @click="activeTab = 'manual'"
          :class="[
            activeTab === 'manual'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          Manual Entry
        </button>
        <button
          @click="activeTab = 'csv'"
          :class="[
            activeTab === 'csv'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          CSV Import
        </button>
        <button
          @click="activeTab = 'publish'"
          :class="[
            activeTab === 'publish'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          Publish Results
        </button>
      </nav>
    </div>

    <!-- Manual Entry Tab -->
    <div v-if="activeTab === 'manual'" class="mt-6">
      <div class="bg-white shadow overflow-hidden sm:rounded-md">
        <div class="px-4 py-5 sm:p-6">
          <h3 class="text-lg leading-6 font-medium text-gray-900">Manual Marks Entry</h3>
          <p class="mt-1 text-sm text-gray-500">Select class, subject, and term to enter marks</p>
          
          <!-- Filters -->
          <div class="mt-6 grid grid-cols-1 gap-6 sm:grid-cols-3">
            <div>
              <label class="block text-sm font-medium text-gray-700">Class</label>
              <select
                v-model="selectedClass"
                @change="handleSelectionChange"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Class</option>
                <option v-for="classroom in classrooms" :key="classroom?.id || 0" :value="classroom?.id">
                  {{ classroom?.name || 'Unknown Class' }}
                </option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Subject</label>
              <select
                v-model="selectedSubject"
                @change="handleSelectionChange"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Subject</option>
                <option v-for="subject in subjects" :key="subject?.id || 0" :value="subject?.id">
                  {{ subject?.name || 'Unknown Subject' }}
                </option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Term</label>
              <select
                v-model="selectedTerm"
                @change="handleSelectionChange"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Term</option>
                <option v-for="term in terms" :key="term?.id || 0" :value="term?.id">
                  {{ term?.name || 'Unknown' }} {{ term?.year || '' }}
                </option>
              </select>
            </div>
          </div>

          <!-- Selection Required Message -->
          <div v-if="!selectedClass || !selectedSubject || !selectedTerm" class="mt-6 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
            <div class="flex">
              <div class="flex-shrink-0">
                <svg class="h-5 w-5 text-yellow-400" viewBox="0 0 20 20" fill="currentColor">
                  <path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd" />
                </svg>
              </div>
              <div class="ml-3">
                <h3 class="text-sm font-medium text-yellow-800">
                  Selection Required
                </h3>
                <div class="mt-2 text-sm text-yellow-700">
                  <p>Please select a class, subject, and term to load the student marks form.</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Student Marks -->
          <div v-if="selectedClass && selectedSubject && selectedTerm && filteredStudents.length > 0" class="mt-6">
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
                      Score
                    </th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-gray-200 bg-white">
                  <tr v-for="student in filteredStudents" :key="student?.id || student?.index_number || Math.random()">
                    <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                      {{ student?.full_name || 'Unknown Student' }}
                    </td>
                    <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {{ student?.index_number || 'N/A' }}
                    </td>
                    <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      <input
                        v-model="formMarks[student.id]"
                        type="number"
                        min="0"
                        max="100"
                        step="0.01"
                        placeholder="Enter score..."
                        class="block w-24 rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
                      />
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="mt-4">
              <button
                @click="submitMarks"
                class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
              >
                Submit Marks
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CSV Import Tab -->
    <div v-if="activeTab === 'csv'" class="mt-6">
      <div class="bg-white shadow overflow-hidden sm:rounded-md">
        <div class="px-4 py-5 sm:p-6">
          <h3 class="text-lg leading-6 font-medium text-gray-900">CSV Import</h3>
          <p class="mt-1 text-sm text-gray-500">Upload a CSV file with student marks</p>
          
          <!-- Sample CSV Downloads -->
          <div class="mt-4 p-4 bg-blue-50 rounded-lg">
            <h4 class="text-sm font-medium text-gray-900 mb-2">Sample CSV Files</h4>
            <p class="text-xs text-gray-600 mb-3">Download sample CSV files to see the correct format:</p>
            <div class="flex flex-wrap gap-2">
              <button
                @click="downloadSampleCSV('general')"
                class="inline-flex items-center px-3 py-1 border border-blue-300 text-xs font-medium rounded-md text-blue-700 bg-white hover:bg-blue-50"
              >
                📄 General Sample
              </button>
              <button
                @click="downloadSampleCSV('form1b')"
                class="inline-flex items-center px-3 py-1 border border-blue-300 text-xs font-medium rounded-md text-blue-700 bg-white hover:bg-blue-50"
              >
                📄 Form 1B Sample
              </button>
              <button
                @click="downloadSampleCSV('form2a')"
                class="inline-flex items-center px-3 py-1 border border-blue-300 text-xs font-medium rounded-md text-blue-700 bg-white hover:bg-blue-50"
              >
                📄 Form 2A Sample
              </button>
            </div>
            <p class="text-xs text-gray-500 mt-2">
              <strong>CSV Format:</strong> index_number,subject_code,score
            </p>
          </div>
          
          <div class="mt-6">
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">Select Term</label>
              <select
                v-model="importTerm"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Term</option>
                <option v-for="term in terms" :key="term?.id || 0" :value="term?.id">
                  {{ term?.name || 'Unknown' }} {{ term?.year || '' }}
                </option>
              </select>
            </div>
            
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-700">CSV File</label>
              <input
                ref="csvFileInput"
                type="file"
                accept=".csv"
                @change="handleFileSelect"
                class="mt-1 block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
              />
            </div>

            <button
              @click="importCSV"
              :disabled="!selectedFile || !importTerm"
              class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:bg-gray-300"
            >
              Import CSV
            </button>
          </div>

          <!-- Import Results -->
          <div v-if="importResults" class="mt-6 p-4 border rounded-lg">
            <h4 class="font-medium">Import Results:</h4>
            <p class="text-green-600">Successfully imported: {{ importResults.success }}</p>
            <p class="text-red-600" v-if="importResults.errors.length > 0">
              Errors: {{ importResults.errors.length }}
            </p>
            <ul v-if="importResults.errors.length > 0" class="mt-2 text-sm text-red-600">
              <li v-for="error in importResults.errors.slice(0, 5)" :key="error">{{ error }}</li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <!-- Publish Results Tab -->
    <div v-if="activeTab === 'publish'" class="mt-6">
      <div class="bg-white shadow overflow-hidden sm:rounded-md">
        <div class="px-4 py-5 sm:p-6">
          <h3 class="text-lg leading-6 font-medium text-gray-900">Publish Results</h3>
          <p class="mt-1 text-sm text-gray-500">Send SMS notifications to guardians</p>
          
          <div class="mt-6 grid grid-cols-1 gap-6 sm:grid-cols-2">
            <div>
              <label class="block text-sm font-medium text-gray-700">Class</label>
              <select
                v-model="publishClass"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Class</option>
                <option v-for="classroom in classrooms" :key="classroom?.id || 0" :value="classroom?.id">
                  {{ classroom?.name || 'Unknown Class' }}
                </option>
              </select>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Term</label>
              <select
                v-model="publishTerm"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Term</option>
                <option v-for="term in terms" :key="term?.id || 0" :value="term?.id">
                  {{ term?.name || 'Unknown' }} {{ term?.year || '' }}
                </option>
              </select>
            </div>
          </div>

          <div class="mt-6">
            <button
              @click="publishResultsAction"
              :disabled="!publishClass || !publishTerm"
              class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:bg-gray-300"
            >
              Publish Results & Send SMS
            </button>
          </div>

          <!-- Publish Results -->
          <div v-if="publishResultsData" class="mt-6">
            <h4 class="font-medium mb-4">SMS Sending Results:</h4>
            <div class="overflow-hidden shadow ring-1 ring-black ring-opacity-5 md:rounded-lg">
              <table class="min-w-full divide-y divide-gray-300">
                <thead class="bg-gray-50">
                  <tr>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                      Student
                    </th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                      Phone
                    </th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wide">
                      Status
                    </th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-gray-200 bg-white">
                  <tr v-for="result in publishResultsData" :key="result.student">
                    <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                      {{ result.student }}
                    </td>
                    <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {{ result.phone }}
                    </td>
                    <td class="px-6 py-4 whitespace-nowrap text-sm">
                      <span :class="result.status === 'sent' ? 'text-green-600' : 'text-red-600'">
                        {{ result.status }}
                      </span>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useApi } from '../composables/useApi'
import type { Mark, Student, Subject, Term, Classroom, CSVImportResult, PublishResult } from '../types'

const { api } = useApi()

// Reactive data
const marks = ref<Mark[]>([])
const students = ref<Student[]>([])
const subjects = ref<Subject[]>([])
const terms = ref<Term[]>([])
const classrooms = ref<Classroom[]>([])
const selectedTerm = ref<number | null>(null)
const selectedClass = ref<number | null>(null)
const selectedSubject = ref<number | null>(null)
const importing = ref(false)
const publishingResults = ref(false)
const publishResultsData = ref<PublishResult[]>([])
const activeTab = ref('manual')
const importTerm = ref<number | null>(null)
const selectedFile = ref<File | null>(null)
const importResults = ref<CSVImportResult | null>(null)
const publishClass = ref<number | null>(null)
const publishTerm = ref<number | null>(null)

// Form marks dictionary (student_id -> score)
const formMarks = ref<{ [key: number]: number | string }>({})
const filteredStudents = ref<Student[]>([])
const loading = ref(false)

// Methods
const loadData = async () => {
  try {
    const [marksRes, studentsRes, subjectsRes, termsRes, classroomsRes] = await Promise.all([
      api.get('/marks/'),
      api.get('/students/'),
      api.get('/subjects/'),
      api.get('/terms/'),
      api.get('/classrooms/')
    ])
    
    console.log('Marks API responses:', {
      marks: marksRes.data,
      students: studentsRes.data,
      subjects: subjectsRes.data,
      terms: termsRes.data,
      classrooms: classroomsRes.data
    })
    
    marks.value = marksRes.data.results || []
    students.value = studentsRes.data.results || []
    subjects.value = subjectsRes.data.results || []
    terms.value = termsRes.data.results || []
    classrooms.value = classroomsRes.data.results || []
    
    console.log('Data loaded:', {
      marks: marks.value.length,
      students: students.value.length,
      subjects: subjects.value.length,
      terms: terms.value.length,
      classrooms: classrooms.value.length
    })
  } catch (error) {
    console.error('Error loading data:', error)
  }
}

// Load students with their existing marks for the selected class, subject, and term
const loadStudentsWithMarks = async () => {
  if (!selectedClass.value || !selectedSubject.value || !selectedTerm.value) {
    filteredStudents.value = []
    formMarks.value = {}
    return
  }
  
  try {
    loading.value = true
    const response = await api.get('/marks/students_with_marks/', {
      params: {
        classroom: selectedClass.value,
        subject: selectedSubject.value,
        term: selectedTerm.value
      }
    })
    
    console.log('Students with marks response:', response.data)
    
    // Set the students data
    filteredStudents.value = response.data.students || []
    
    // Pre-populate the form with existing marks
    formMarks.value = {}
    response.data.students.forEach((student: any) => {
      if (student.score !== null && student.score !== undefined) {
        formMarks.value[student.id] = student.score
      }
    })
    
    console.log('Form marks populated:', formMarks.value)
    
  } catch (error) {
    console.error('Error loading students with marks:', error)
    filteredStudents.value = []
    formMarks.value = {}
  } finally {
    loading.value = false
  }
}

// Watch for changes in selection to update filtered students and marks
const handleSelectionChange = () => {
  // Only load students with marks if all three selections are made
  if (selectedClass.value && selectedSubject.value && selectedTerm.value) {
    loadStudentsWithMarks()
  } else {
    // Clear students if not all selections are made
    filteredStudents.value = []
    formMarks.value = {}
  }
}

const submitMarks = async () => {
  if (!selectedClass.value || !selectedTerm.value || !selectedSubject.value) {
    alert('Please select class, term, and subject')
    return
  }

  try {
    const marksToSubmit = []
    
    // Prepare marks data for submission
    for (const [studentId, score] of Object.entries(formMarks.value)) {
      if (score !== '' && score !== null && score !== undefined) {
        marksToSubmit.push({
          student: parseInt(studentId),
          subject: selectedSubject.value,
          term: selectedTerm.value,
          score: parseFloat(score.toString())
        })
      }
    }
    
    if (marksToSubmit.length === 0) {
      alert('Please enter at least one mark')
      return
    }
    
    console.log('Submitting marks:', marksToSubmit)
    
    // Submit marks using the manual_entry endpoint
    const response = await api.post('/marks/manual_entry/', {
      marks: marksToSubmit
    })
    
    console.log('Submit response:', response.data)
    
    const results = response.data
    if (results.success > 0) {
      let message = `Successfully submitted ${results.success} marks!`
      if (results.errors.length > 0) {
        message += `\n${results.errors.length} marks had errors.`
      }
      alert(message)
    } else {
      alert('No marks were submitted successfully.')
    }
    
    // Reload the students with marks after successful submission
    loadStudentsWithMarks()
    
  } catch (error) {
    console.error('Error submitting marks:', error)
    alert('Error submitting marks. Please try again.')
  }
}

const handleFileSelect = (event: Event) => {
  const target = event.target as HTMLInputElement
  if (target.files && target.files[0]) {
    selectedFile.value = target.files[0]
  }
}

const importCSV = async () => {
  if (!selectedFile.value || !importTerm.value) {
    alert('Please select a file and term')
    return
  }
  
  try {
    importing.value = true
    importResults.value = null
    const formData = new FormData()
    formData.append('csv_file', selectedFile.value)
    formData.append('term', importTerm.value.toString())
    
    const response = await api.post('/marks/import-csv/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    console.log('Import result:', response.data)
    importResults.value = response.data
    await loadData()
  } catch (error) {
    console.error('Error importing CSV:', error)
    importResults.value = {
      success: 0,
      total: 0,
      errors: ['Failed to import CSV file. Please check the format and try again.']
    }
  } finally {
    importing.value = false
  }
}

const downloadSampleCSV = async (type: string) => {
  try {
    const response = await api.get(`/sample-csv/${type}/`, {
      responseType: 'blob'
    })
    
    const blob = new Blob([response.data], { type: 'text/csv;charset=utf-8;' })
    const link = document.createElement('a')
    
    if (link.download !== undefined) {
      const url = URL.createObjectURL(blob)
      link.setAttribute('href', url)
      link.setAttribute('download', `sample_marks_${type}.csv`)
      link.style.visibility = 'hidden'
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
      URL.revokeObjectURL(url)
    }
  } catch (error) {
    console.error('Error downloading sample CSV:', error)
    alert('Error downloading sample file. Please try again.')
  }
}

const publishResultsAction = async () => {
  if (!publishClass.value || !publishTerm.value) {
    alert('Please select a class and term')
    return
  }
  
  try {
    publishingResults.value = true
    const response = await api.post('/marks/publish_results/', {
      classroom_id: publishClass.value,
      term_id: publishTerm.value
    })
    
    publishResultsData.value = response.data.results
    alert(response.data.message)
  } catch (error: any) {
    console.error('Error publishing results:', error)
    alert(error.response?.data?.error || 'Error publishing results')
  } finally {
    publishingResults.value = false
  }
}

onMounted(() => {
  loadData()
})
</script>
