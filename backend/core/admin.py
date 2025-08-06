from django.contrib import admin
from .models import SchoolInfo, Term, Classroom, Subject, Student, Mark, SMSConfig, SMSLog


@admin.register(SchoolInfo)
class SchoolInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'contact_email', 'current_term']
    list_filter = ['current_term']
    search_fields = ['name', 'location']


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ['name', 'year', 'start_date', 'end_date']
    list_filter = ['year', 'name']
    ordering = ['-year', 'name']


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_code']
    search_fields = ['name', 'short_code']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'index_number', 'classroom', 'guardian_name', 'guardian_phone']
    list_filter = ['classroom']
    search_fields = ['full_name', 'index_number', 'guardian_name']
    ordering = ['full_name']


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'term', 'score', 'created_at']
    list_filter = ['term', 'subject', 'student__classroom']
    search_fields = ['student__full_name', 'student__index_number']
    ordering = ['-created_at']


@admin.register(SMSConfig)
class SMSConfigAdmin(admin.ModelAdmin):
    list_display = ['provider', 'sender_id', 'is_active', 'created_at']
    list_filter = ['is_active', 'provider']
    fields = ['provider', 'api_key', 'sender_id', 'base_url', 'is_active']


@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = ['student', 'term', 'phone_number', 'status', 'sent_at', 'created_at']
    list_filter = ['status', 'term']
    search_fields = ['student__full_name', 'phone_number']
    readonly_fields = ['created_at', 'sent_at', 'response_data']
    ordering = ['-created_at']
