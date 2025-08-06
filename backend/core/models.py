from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal


class Term(models.Model):
    TERM_CHOICES = [
        ('1st Term', '1st Term'),
        ('2nd Term', '2nd Term'),
        ('3rd Term', '3rd Term'),
    ]
    
    name = models.CharField(max_length=20, choices=TERM_CHOICES)
    year = models.IntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    
    class Meta:
        unique_together = ['name', 'year']
        ordering = ['-year', 'name']
    
    def __str__(self):
        return f"{self.name} {self.year}"


class SchoolInfo(models.Model):
    name = models.CharField(max_length=200)
    motto = models.CharField(max_length=300, blank=True)
    location = models.CharField(max_length=200)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=15)
    current_term = models.ForeignKey(Term, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        verbose_name = "School Information"
        verbose_name_plural = "School Information"
    
    def __str__(self):
        return self.name


class Classroom(models.Model):
    name = models.CharField(max_length=50, unique=True)  # e.g., JHS 1, JHS 2
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    short_code = models.CharField(max_length=10, unique=True)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.short_code})"


class Student(models.Model):
    full_name = models.CharField(max_length=200)
    index_number = models.CharField(max_length=20, unique=True)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='students')
    guardian_name = models.CharField(max_length=200)
    guardian_phone = models.CharField(max_length=15)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['full_name']
    
    def __str__(self):
        return f"{self.full_name} ({self.index_number})"


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    score = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0')), MaxValueValidator(Decimal('100'))]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['student', 'subject', 'term']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student.full_name} - {self.subject.short_code}: {self.score}"


class ClassPosition(models.Model):
    """Class position for students based on marks per subject per term"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='positions')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    position = models.PositiveIntegerField()
    total_students = models.PositiveIntegerField()
    score = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['student', 'subject', 'term']
        ordering = ['position']
    
    def __str__(self):
        return f"{self.student.full_name} - {self.subject.short_code} (Position {self.position}/{self.total_students})"


class SMSConfig(models.Model):
    provider = models.CharField(max_length=50, default='default')
    api_key = models.CharField(max_length=200)
    sender_id = models.CharField(max_length=20)
    base_url = models.URLField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "SMS Configuration"
        verbose_name_plural = "SMS Configurations"
    
    def __str__(self):
        return f"{self.provider} SMS Config"
    
    @classmethod
    def get_active_config(cls):
        return cls.objects.filter(is_active=True).first()


class SMSLog(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
        ('delivered', 'Delivered'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='sms_logs')
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    message = models.TextField()
    phone_number = models.CharField(max_length=15)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    sent_at = models.DateTimeField(null=True, blank=True)
    response_data = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"SMS to {self.student.full_name} - {self.status}"
