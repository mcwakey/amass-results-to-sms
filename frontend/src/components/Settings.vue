<template>
  <div class="px-4 py-6 sm:px-0">
    <div class="sm:flex sm:items-center">
      <div class="sm:flex-auto">
        <h1 class="text-xl font-semibold text-gray-900">Settings</h1>
        <p class="mt-2 text-sm text-gray-700">Manage school information and SMS configuration</p>
      </div>
    </div>

    <!-- Tab Navigation -->
    <div class="mt-6">
      <nav class="flex space-x-8" aria-label="Tabs">
        <button
          @click="activeTab = 'school'"
          :class="[
            activeTab === 'school'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          School Info
        </button>
        <button
          @click="activeTab = 'sms'"
          :class="[
            activeTab === 'sms'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          SMS Config
        </button>
        <button
          @click="activeTab = 'classes'"
          :class="[
            activeTab === 'classes'
              ? 'border-blue-500 text-blue-600'
              : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300',
            'whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm'
          ]"
        >
          Classes & Subjects
        </button>
      </nav>
    </div>

    <!-- School Info Tab -->
    <div v-if="activeTab === 'school'" class="mt-6">
      <div class="bg-white shadow overflow-hidden sm:rounded-md">
        <div class="px-4 py-5 sm:p-6">
          <h3 class="text-lg leading-6 font-medium text-gray-900">School Information</h3>
          <form @submit.prevent="saveSchoolInfo" class="mt-6 space-y-6">
            <div>
              <label class="block text-sm font-medium text-gray-700">School Name</label>
              <input
                v-model="schoolForm.name"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Motto</label>
              <input
                v-model="schoolForm.motto"
                type="text"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Location</label>
              <input
                v-model="schoolForm.location"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Contact Email</label>
              <input
                v-model="schoolForm.contact_email"
                type="email"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Contact Phone</label>
              <input
                v-model="schoolForm.contact_phone"
                type="tel"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Current Term</label>
              <select
                v-model="schoolForm.current_term_id"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              >
                <option value="">Select Current Term</option>
                <option v-for="term in terms" :key="term.id" :value="term.id">
                  {{ term.name }} {{ term.year }}
                </option>
              </select>
            </div>
            <div>
              <button
                type="submit"
                class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
              >
                Save School Info
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- SMS Config Tab -->
    <div v-if="activeTab === 'sms'" class="mt-6">
      <div class="bg-white shadow overflow-hidden sm:rounded-md">
        <div class="px-4 py-5 sm:p-6">
          <h3 class="text-lg leading-6 font-medium text-gray-900">SMS Configuration</h3>
          <p class="mt-1 text-sm text-gray-600">
            Configure SMS settings for Nalo Solutions API. The system will send JSON requests with auth_key header.
          </p>
          <form @submit.prevent="saveSMSConfig" class="mt-6 space-y-6">
            <div>
              <label class="block text-sm font-medium text-gray-700">Provider</label>
              <input
                v-model="smsForm.provider"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">API Key</label>
              <input
                v-model="smsForm.api_key"
                type="password"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Sender ID</label>
              <input
                v-model="smsForm.sender_id"
                type="text"
                required
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700">Base URL</label>
              <input
                v-model="smsForm.base_url"
                type="url"
                required
                placeholder="https://sms.nalosolutions.com/smsbackend/Resl_Nalo/send-message/"
                class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
              />
            </div>
            <div class="flex items-center">
              <input
                v-model="smsForm.is_active"
                type="checkbox"
                class="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
              />
              <label class="ml-2 block text-sm text-gray-900">Active</label>
            </div>
            <div class="flex space-x-4">
              <button
                type="submit"
                class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
              >
                Save SMS Config
              </button>
              <button
                type="button"
                @click="testSMS"
                class="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
              >
                Test SMS
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Classes & Subjects Tab -->
    <div v-if="activeTab === 'classes'" class="mt-6">
      <div class="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <!-- Classes -->
        <div class="bg-white shadow overflow-hidden sm:rounded-md">
          <div class="px-4 py-5 sm:p-6">
            <div class="flex items-center justify-between mb-4">
              <h3 class="text-lg leading-6 font-medium text-gray-900">Classes</h3>
              <button
                @click="showAddClassModal = true"
                class="inline-flex items-center px-3 py-2 border border-transparent text-xs font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700"
              >
                Add Class
              </button>
            </div>
            <div class="space-y-2">
              <div
                v-for="classroom in classrooms"
                :key="classroom.id"
                class="flex items-center justify-between p-3 border rounded-lg"
              >
                <div class="flex-1">
                  <p class="font-medium">{{ classroom.name }} <span class="text-xs text-gray-400">(ID: {{ classroom.id }})</span></p>
                  <p class="text-sm text-gray-500">{{ classroom.description }}</p>
                </div>
                <div class="flex items-center space-x-3">
                  <button
                    @click="toggleClassroomStatus(classroom)"
                    :class="[
                      'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium',
                      classroom.active 
                        ? 'bg-green-100 text-green-800 hover:bg-green-200' 
                        : 'bg-red-100 text-red-800 hover:bg-red-200'
                    ]"
                  >
                    {{ classroom.active ? 'Active' : 'Inactive' }}
                  </button>
                  <button
                    @click="editClassroom(classroom)"
                    class="text-blue-600 hover:text-blue-900"
                  >
                    Edit
                  </button>
                  <button
                    @click="deleteClassroom(classroom.id)"
                    class="text-red-600 hover:text-red-900"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Subjects -->
        <div class="bg-white shadow overflow-hidden sm:rounded-md">
          <div class="px-4 py-5 sm:p-6">
            <div class="flex items-center justify-between mb-4">
              <h3 class="text-lg leading-6 font-medium text-gray-900">Subjects</h3>
              <button
                @click="showAddSubjectModal = true"
                class="inline-flex items-center px-3 py-2 border border-transparent text-xs font-medium rounded-md text-white bg-green-600 hover:bg-green-700"
              >
                Add Subject
              </button>
            </div>
            <div class="space-y-2">
              <div
                v-for="subject in subjects"
                :key="subject.id"
                class="flex items-center justify-between p-3 border rounded-lg"
              >
                <div class="flex-1">
                  <p class="font-medium">{{ subject.name }} <span class="text-xs text-gray-400">(ID: {{ subject.id }})</span></p>
                  <p class="text-sm text-gray-500">Code: {{ subject.short_code }}</p>
                </div>
                <div class="flex items-center space-x-3">
                  <button
                    @click="toggleSubjectStatus(subject)"
                    :class="[
                      'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium',
                      subject.active 
                        ? 'bg-green-100 text-green-800 hover:bg-green-200' 
                        : 'bg-red-100 text-red-800 hover:bg-red-200'
                    ]"
                  >
                    {{ subject.active ? 'Active' : 'Inactive' }}
                  </button>
                  <button
                    @click="editSubject(subject)"
                    class="text-blue-600 hover:text-blue-900"
                  >
                    Edit
                  </button>
                  <button
                    @click="deleteSubject(subject.id)"
                    class="text-red-600 hover:text-red-900"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Add/Edit Class Modal -->
    <div v-if="showAddClassModal" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
      <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
        <h3 class="text-lg font-medium text-gray-900 mb-4">{{ editingClassroom ? 'Edit Class' : 'Add New Class' }}</h3>
        <form @submit.prevent="addClass">
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700">Class Name</label>
            <input
              v-model="classForm.name"
              type="text"
              required
              class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            />
          </div>
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700">Description</label>
            <textarea
              v-model="classForm.description"
              class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            ></textarea>
          </div>
          <div class="mb-4">
            <label class="flex items-center">
              <input
                v-model="classForm.active"
                type="checkbox"
                class="rounded border-gray-300 text-blue-600 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              />
              <span class="ml-2 text-sm font-medium text-gray-700">Active Class</span>
            </label>
          </div>
          <div class="flex justify-end space-x-3">
            <button
              type="button"
              @click="showAddClassModal = false; editingClassroom = null"
              class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200"
            >
              Cancel
            </button>
            <button
              type="submit"
              class="px-4 py-2 text-sm font-medium text-white bg-blue-600 border border-transparent rounded-md hover:bg-blue-700"
            >
              {{ editingClassroom ? 'Update Class' : 'Add Class' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Add/Edit Subject Modal -->
    <div v-if="showAddSubjectModal" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
      <div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
        <h3 class="text-lg font-medium text-gray-900 mb-4">{{ editingSubject ? 'Edit Subject' : 'Add New Subject' }}</h3>
        <form @submit.prevent="addSubject">
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700">Subject Name</label>
            <input
              v-model="subjectForm.name"
              type="text"
              required
              class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            />
          </div>
          <div class="mb-4">
            <label class="block text-sm font-medium text-gray-700">Short Code</label>
            <input
              v-model="subjectForm.short_code"
              type="text"
              required
              class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            />
          </div>
          <div class="mb-4">
            <label class="flex items-center">
              <input
                v-model="subjectForm.active"
                type="checkbox"
                class="rounded border-gray-300 text-blue-600 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              />
              <span class="ml-2 text-sm font-medium text-gray-700">Active Subject</span>
            </label>
          </div>
          <div class="flex justify-end space-x-3">
            <button
              type="button"
              @click="showAddSubjectModal = false; editingSubject = null"
              class="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded-md hover:bg-gray-200"
            >
              Cancel
            </button>
            <button
              type="submit"
              class="px-4 py-2 text-sm font-medium text-white bg-green-600 border border-transparent rounded-md hover:bg-green-700"
            >
              {{ editingSubject ? 'Update Subject' : 'Add Subject' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useApi } from '../composables/useApi'
import type { Term, Classroom, Subject } from '../types'

const { api } = useApi()

const activeTab = ref('school')
const terms = ref<Term[]>([])
const classrooms = ref<Classroom[]>([])
const subjects = ref<Subject[]>([])

const showAddClassModal = ref(false)
const showAddSubjectModal = ref(false)
const editingClassroom = ref<Classroom | null>(null)
const editingSubject = ref<Subject | null>(null)

const schoolForm = reactive({
  name: '',
  motto: '',
  location: '',
  contact_email: '',
  contact_phone: '',
  current_term_id: ''
})

const smsForm = reactive({
  provider: '',
  api_key: '',
  sender_id: '',
  base_url: '',
  is_active: true
})

const classForm = reactive({
  name: '',
  description: '',
  active: true
})

const subjectForm = reactive({
  name: '',
  short_code: '',
  active: true
})

const loadSchoolInfo = async () => {
  try {
    const response = await api.get('/school-info/')
    const data = response.data.results?.[0] || response.data[0]
    if (data) {
      Object.assign(schoolForm, data)
    }
  } catch (error) {
    console.error('Failed to load school info:', error)
  }
}

const loadSMSConfig = async () => {
  try {
    const response = await api.get('/sms-config/')
    const data = response.data.results?.[0] || response.data[0]
    if (data) {
      Object.assign(smsForm, data)
    }
  } catch (error) {
    console.error('Failed to load SMS config:', error)
  }
}

const loadTerms = async () => {
  try {
    const response = await api.get('/terms/')
    terms.value = response.data.results || response.data
  } catch (error) {
    console.error('Failed to load terms:', error)
  }
}

const loadClassrooms = async () => {
  try {
    const response = await api.get('/classrooms/')
    classrooms.value = response.data.results || response.data
  } catch (error) {
    console.error('Failed to load classrooms:', error)
  }
}

const loadSubjects = async () => {
  try {
    const response = await api.get('/subjects/')
    subjects.value = response.data.results || response.data
  } catch (error) {
    console.error('Failed to load subjects:', error)
  }
}

const saveSchoolInfo = async () => {
  try {
    const response = await api.get('/school-info/')
    const existing = response.data.results?.[0] || response.data[0]
    
    if (existing) {
      await api.put(`/school-info/${existing.id}/`, schoolForm)
    } else {
      await api.post('/school-info/', schoolForm)
    }
    alert('School information saved successfully!')
  } catch (error) {
    console.error('Failed to save school info:', error)
    alert('Failed to save school information')
  }
}

const saveSMSConfig = async () => {
  try {
    const response = await api.get('/sms-config/')
    const existing = response.data.results?.[0] || response.data[0]
    
    if (existing) {
      await api.put(`/sms-config/${existing.id}/`, smsForm)
    } else {
      await api.post('/sms-config/', smsForm)
    }
    alert('SMS configuration saved successfully!')
  } catch (error) {
    console.error('Failed to save SMS config:', error)
    alert('Failed to save SMS configuration')
  }
}

const testSMS = async () => {
  const phone = prompt('Enter phone number to test SMS:')
  if (!phone) return

  try {
    const response = await api.get('/sms-config/')
    const config = response.data.results?.[0] || response.data[0]
    
    if (!config) {
      alert('No SMS configuration found. Please save the configuration first.')
      return
    }

    const result = await api.post(`/sms-config/${config.id}/test_sms/`, {
      phone,
      message: 'Test message from Student SMS System'
    })
    
    if (result.data.success) {
      alert('Test SMS sent successfully!')
    } else {
      alert(`Failed to send test SMS: ${result.data.error}`)
    }
  } catch (error) {
    console.error('Failed to send test SMS:', error)
    alert('Failed to send test SMS')
  }
}

const addClass = async () => {
  try {
    if (editingClassroom.value) {
      await api.put(`/classrooms/${editingClassroom.value.id}/`, classForm)
    } else {
      await api.post('/classrooms/', classForm)
    }
    showAddClassModal.value = false
    editingClassroom.value = null
    Object.assign(classForm, { name: '', description: '', active: true })
    loadClassrooms()
  } catch (error) {
    console.error('Failed to save class:', error)
    alert('Failed to save class')
  }
}

const addSubject = async () => {
  try {
    if (editingSubject.value) {
      await api.put(`/subjects/${editingSubject.value.id}/`, subjectForm)
    } else {
      await api.post('/subjects/', subjectForm)
    }
    showAddSubjectModal.value = false
    editingSubject.value = null
    Object.assign(subjectForm, { name: '', short_code: '', active: true })
    loadSubjects()
  } catch (error) {
    console.error('Failed to save subject:', error)
    alert('Failed to save subject')
  }
}

const deleteClassroom = async (id: number) => {
  if (confirm('Are you sure you want to delete this class?')) {
    try {
      await api.delete(`/classrooms/${id}/`)
      loadClassrooms()
    } catch (error) {
      console.error('Failed to delete classroom:', error)
      alert('Failed to delete classroom')
    }
  }
}

const editClassroom = (classroom: Classroom) => {
  editingClassroom.value = classroom
  classForm.name = classroom.name || ''
  classForm.description = classroom.description || ''
  classForm.active = classroom.active !== undefined ? classroom.active : true
  showAddClassModal.value = true
}

const toggleClassroomStatus = async (classroom: Classroom) => {
  try {
    await api.patch(`/classrooms/${classroom.id}/`, { active: !classroom.active })
    loadClassrooms()
  } catch (error) {
    console.error('Failed to update classroom status:', error)
    alert('Failed to update classroom status')
  }
}

const deleteSubject = async (id: number) => {
  if (confirm('Are you sure you want to delete this subject?')) {
    try {
      await api.delete(`/subjects/${id}/`)
      loadSubjects()
    } catch (error) {
      console.error('Failed to delete subject:', error)
      alert('Failed to delete subject')
    }
  }
}

const editSubject = (subject: Subject) => {
  editingSubject.value = subject
  subjectForm.name = subject.name
  subjectForm.short_code = subject.short_code
  subjectForm.active = subject.active !== undefined ? subject.active : true
  showAddSubjectModal.value = true
}

const toggleSubjectStatus = async (subject: Subject) => {
  try {
    await api.patch(`/subjects/${subject.id}/`, { active: !subject.active })
    loadSubjects()
  } catch (error) {
    console.error('Failed to update subject status:', error)
    alert('Failed to update subject status')
  }
}

onMounted(() => {
  loadSchoolInfo()
  loadSMSConfig()
  loadTerms()
  loadClassrooms()
  loadSubjects()
})
</script>
