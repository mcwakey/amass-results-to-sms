# GitHub Copilot Instructions for Student Marks SMS System

<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## 📌 Project Overview

**Student Marks SMS System** is a full-stack application built for Ghanaian schools to manage student performance records and automatically notify guardians via SMS.

### ✨ Core Features
- Student data management (names, classes, guardians)
- Term-based subject marks (manual entry and CSV import)
- Automatic SMS generation and delivery per student
- Configurable school settings and SMS gateway
- Publish results with class position and averages

---

## 🏗️ Architecture

| Layer      | Stack                                        | Path          |
|------------|----------------------------------------------|---------------|
| Backend    | Django + Django REST Framework (DRF)         | `/backend/`   |
| Frontend   | Vue 3 + TypeScript + Tailwind CSS + shadcn/ui| `/frontend/`  |

---

## 🐍 Django Backend (Located in `/backend/`)

### 🧱 Key Models
- `SchoolInfo`: School name, motto, location, contact, and active term
- `Term`: Academic term/year with start and end dates
- `Classroom`: Class names (e.g., JHS 1), used to group students
- `Subject`: School subjects (e.g., English, Math) with short codes
- `Student`: Student name, index number, class, and guardian contact
- `Mark`: Stores student’s marks per subject per term
- `SMSLog`: Logs of SMS messages sent to guardians
- `SMSConfig`: Stores SMS provider settings (API key, sender ID, base URL)

### 📊 API Design
- Use Django REST Framework ViewSets and Serializers
- Secure endpoints with Django Authentication
- Include pagination and filtering where applicable
- Validate unique constraints (e.g., index_number)

### 🧪 Business Logic
- Average calculation per student
- Class position logic with tie handling
- Report message template builder per student
- Async SMS sending logic (e.g., Celery/Threading)
- CSV validation before bulk mark import

---

## 📁 Vue 3 Frontend (Located in `/frontend/`)

### 🛠️ Framework Setup
- Use **Vue 3 Composition API** with TypeScript
- Styling: Tailwind CSS
- UI Components: shadcn/ui (form, table, modal, toast)
- State Management: Pinia
- Routing: Vue Router
- API: Axios with global interceptors

### 🧩 Key Interfaces & Views
- `SchoolConfigView`: Edit school name, motto, and active term
- `ClassListView`: Create/edit/delete classroom info
- `SubjectView`: Manage subjects and short codes
- `StudentListView`: Filter/search students by class
- `MarkEntryView`: Manual mark entry by class/subject/term
- `CSVUploadView`: Upload and import student marks via CSV
- `ResultPublishView`: Publish results and trigger SMS generation
- `SMSConfigView`: Set and test SMS provider API config

---

## 🔁 API Endpoint Conventions

| Method | Endpoint                     | Purpose                         |
|--------|------------------------------|---------------------------------|
| GET    | `/api/students/`             | List and search students        |
| POST   | `/api/marks/import/`         | Import marks from CSV           |
| POST   | `/api/marks/manual/`         | Manual entry of marks           |
| POST   | `/api/publish/`              | Publish results and send SMS    |
| GET/PUT| `/api/settings/school/`      | View/update school information  |
| GET/PUT| `/api/settings/sms/`         | Configure SMS provider settings |

---

## ✅ Development Standards

### Backend
- Use Django REST Framework ViewSets
- Create serializers for all input/output models
- Use `pre_save` or signals to auto-calculate averages if needed
- Handle errors and validation cleanly
- Use `.env` for sensitive credentials (SMS keys)

### Frontend
- Use Tailwind utilities and avoid raw CSS
- Use shadcn/ui for all interactive UI: modals, buttons, alerts
- Use TypeScript interfaces to define API data structures
- Split pages into composables and maintainable components
- Handle form validations (Zod or custom rules)

---

## 📦 SMS Sending Requirements

- Support any SMS API with:
  - Base URL
  - API Key
  - Sender ID
  - Phone number and message parameters
- Store SMS delivery result and status code in `SMSLog`
- Provide “Test SMS” button in config UI

---

## 📤 CSV Upload Format

Expected headers:
```
index_number,subject_code,score
```

Before insert:
- Validate student and subject codes
- Validate numeric score
- Match term and class from dropdown on UI

---

## 🧠 Additional Suggestions for Copilot Chat

Use questions like:
- “How do I compute class positions with tied averages?”
- “Suggest a DRF ViewSet to handle mark entry”
- “Write a shadcn/ui modal with Tailwind form for student input”
- “Generate a function to build SMS messages per student”

---

## 📌 Final Notes

- Aim for clean separation of concerns between backend and frontend
- Commit readable, typed code (especially on frontend)
- Keep configuration dynamic for multiple schools in the future
- Keep SMS sending logic modular for easy API switching

---
