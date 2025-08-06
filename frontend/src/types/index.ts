// API Response Types
export interface ApiResponse<T = any> {
  success: boolean
  data?: T
  message?: string
  error?: string
}

// Model Types
export interface SchoolInfo {
  id: number
  name: string
  address: string
  phone: string
  email: string
  logo?: string
  principal_name: string
  motto?: string
  created_at: string
  updated_at: string
}

export interface Term {
  id: number
  name: string
  year: number
  start_date: string
  end_date: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Classroom {
  id: number
  name: string
  description?: string
  active: boolean
  level?: string
  capacity?: number
  created_at: string
  updated_at: string
}

export interface Subject {
  id: number
  name: string
  short_code: string
  active: boolean
  description?: string
  created_at: string
  updated_at: string
}

export interface Student {
  id: number
  index_number: string
  first_name: string
  last_name: string
  middle_name?: string
  full_name: string
  date_of_birth: string
  gender: 'M' | 'F'
  phone_number?: string
  address?: string
  guardian_name: string
  guardian_phone: string
  guardian_email?: string
  classroom: Classroom
  active: boolean
  enrollment_date: string
  created_at: string
  updated_at: string
}

// API response format for students list
export interface StudentListItem {
  id: number
  full_name: string
  index_number: string
  classroom_name: string
  guardian_name: string
  guardian_phone: string
  active: boolean
}

export interface Mark {
  id: number
  student: Student
  subject: Subject
  term: Term
  score: number
  created_at: string
  updated_at: string
}

export interface SMSConfig {
  id: number
  provider_name: string
  api_key: string
  base_url: string
  sender_id: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface SMSLog {
  id: number
  student: Student
  term: Term
  message: string
  phone_number: string
  status: 'pending' | 'sent' | 'failed'
  sent_at?: string
  response_data?: any
  created_at: string
  updated_at: string
}

export interface ClassPosition {
  id: number
  student: number
  student_name: string
  student_index: string
  subject: number
  subject_name: string
  subject_code: string
  term: number
  term_name: string
  classroom: number
  classroom_name: string
  position: number
  total_students: number
  score: number
  created_at: string
}

// Form Types
export interface StudentForm {
  index_number: string
  full_name: string
  guardian_name: string
  guardian_phone: string
  classroom: number
  active: boolean
}

export interface MarkForm {
  student: number
  subject: number
  term: number
  score: number
}

export interface CSVImportResult {
  success: number
  errors: string[]
  total: number
}

export interface PublishResult {
  student: string
  phone: string
  status: 'sent' | 'failed' | 'no_marks'
  message: string
  message_preview?: string
}

// Filter Types
export interface StudentFilters {
  classroom?: number
  gender?: 'M' | 'F'
  search?: string
  is_active?: boolean
}

export interface MarkFilters {
  term?: number
  classroom?: number
  subject?: number
  student?: number
}
